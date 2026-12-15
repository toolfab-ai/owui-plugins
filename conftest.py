import os
import subprocess
import sys
import time
from pathlib import Path

import httpx
import pytest

from tests.owui_client import OwuiClient

_BASELINE_OPEN_WEBUI_MODULES = {
    name: module
    for name, module in list(sys.modules.items())
    if name == "open_webui" or name.startswith("open_webui.")
}


def _restore_open_webui_modules() -> None:
    """Reset ``open_webui*`` entries in ``sys.modules`` to their session-start state.

    Some unit test modules install ``MagicMock`` stand-ins for ``open_webui`` at import
    time and never remove them. Left in place, those stand-ins make later modules'
    ``open_webui`` imports succeed when they are meant to fail.
    """
    for name in [n for n in sys.modules if n == "open_webui" or n.startswith("open_webui.")]:
        del sys.modules[name]
    sys.modules.update(_BASELINE_OPEN_WEBUI_MODULES)


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item: pytest.Item) -> None:
    # Only memory-islands needs a clean ``open_webui`` import state: its tests check the
    # missing-import path. iterative-research installs mocks that its own tests depend on.
    if "memory-islands" in str(item.fspath):
        _restore_open_webui_modules()


@pytest.fixture(scope="session")
def owui_url() -> str:
    """Start or connect to Open WebUI and return its base URL.

    Set ``OWUI_URL`` to skip podman-compose lifecycle (manual mode).
    """
    url = os.environ.get("OWUI_URL")
    if url:
        yield url
    else:
        compose_file = Path(__file__).parent / "tests" / "compose.yml"
        port = os.environ.get("OWUI_PORT", "3000")
        env = os.environ.copy()
        env["OWUI_PORT"] = port
        env.setdefault("PODMAN_COMPOSE_PROVIDER", "podman-compose")

        subprocess.run(
            ["podman", "compose", "-f", str(compose_file), "up", "-d", "--remove-orphans"],
            check=True,
            env=env,
        )

        url = f"http://localhost:{port}"

        deadline = time.time() + 120
        while time.time() < deadline:
            try:
                r = httpx.get(f"{url}/api/auth", timeout=5.0)
                if r.status_code == 200:
                    break
            except httpx.HTTPError:
                pass
            time.sleep(2)
        else:
            subprocess.run(
                ["podman", "compose", "-f", str(compose_file), "down", "-v"],
                env=env,
            )
            raise RuntimeError(f"Open WebUI did not become ready within 120s at {url}")

        yield url

        subprocess.run(
            ["podman", "compose", "-f", str(compose_file), "down", "-v"],
            env=env,
        )


@pytest.fixture(scope="session")
async def owui_admin_token(owui_url: str) -> str:
    """Sign in once per session; reuse the token so tests don't hit the sign-in rate limit."""
    client = OwuiClient(owui_url)
    try:
        await client.signup()
    except RuntimeError:
        await client.signin()
    token = client.token
    await client.close()
    return token


@pytest.fixture
async def owui_client(owui_url: str, owui_admin_token: str) -> OwuiClient:
    client = OwuiClient(owui_url)
    client.token = owui_admin_token
    yield client
    await client.close()
