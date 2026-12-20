"""Terminal UI interface for Goggles, powered by Prism."""

from __future__ import annotations

from prism import (
    UI,
    Spinner,
    add_agent_args,
    add_color_args,
    apply_agent_args,
    apply_color_args,
    confirm_input,
    detect_color_support,
    get_agent_env,
    get_json_env,
    get_terminal_columns,
    handle_agent_args,
    handle_color_args,
    multiselect_menu,
    prompt_input,
    render_error_panel,
    render_panel,
    select_menu,
    spinner_context,
    strip_ansi,
    visual_len,
)

try:
    from prism import get_toon_env
except ImportError:
    get_toon_env = None  # type: ignore

try:
    from prism import searchbox
except ImportError:
    try:
        from prism.searchbox import searchbox
    except ImportError:
        searchbox = None  # type: ignore

try:
    from prism import render_table
except ImportError:
    try:
        from prism.table import render_table
    except ImportError:
        render_table = None  # type: ignore

try:
    from prism import render_status_card
except ImportError:
    try:
        from prism.cards import render_status_card
    except ImportError:
        render_status_card = None  # type: ignore

try:
    from prism import HelpBuilder, render_help
except ImportError:
    try:
        from prism.help import HelpBuilder, render_help
    except ImportError:
        HelpBuilder = None  # type: ignore
        render_help = None  # type: ignore

try:
    from prism import handle_version_arg
except ImportError:
    try:
        from prism.color import handle_version_arg
    except ImportError:
        handle_version_arg = None  # type: ignore

ui = UI(app_name="goggles", icon="🥽", badge_color="1;36")

__all__ = [
    "ui",
    "UI",
    "Spinner",
    "spinner_context",
    "detect_color_support",
    "add_color_args",
    "apply_color_args",
    "handle_color_args",
    "handle_version_arg",
    "add_agent_args",
    "apply_agent_args",
    "handle_agent_args",
    "get_agent_env",
    "get_json_env",
    "get_toon_env",
    "HelpBuilder",
    "render_help",
    "render_panel",
    "render_error_panel",
    "render_status_card",
    "render_table",
    "searchbox",
    "prompt_input",
    "confirm_input",
    "select_menu",
    "multiselect_menu",
    "strip_ansi",
    "visual_len",
    "get_terminal_columns",
]
