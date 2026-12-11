"""SDLC Agent MVP Package."""
__version__ = "0.1.0"

# Match the existing CLI/core import layout when ADK imports this package.
import sys
from pathlib import Path
_agent_root = str(Path(__file__).resolve().parent)
if _agent_root not in sys.path:
    sys.path.insert(0, _agent_root)

from core.config import load_config
from core.adk_agent import create_root_agent

# Root agent for ADK CLI (`adk run`, `adk web`)
def get_root_agent():
    """Get root agent for ADK CLI entrypoint."""
    config = load_config()
    return create_root_agent(config)

# Export for `adk run`/`adk web`
root_agent = get_root_agent()