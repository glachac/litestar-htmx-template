from litestar import Litestar
from litestar.static_files import StaticFilesConfig
from litestar.plugins.htmx import HTMXPlugin
from litestar.contrib.jinja import JinjaTemplateEngine
from litestar.template.config import TemplateConfig
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from .routes import routes





app = Litestar(
    route_handlers=[routes],
    plugins=[HTMXPlugin()],
    template_config=TemplateConfig(
        directory=Path(__file__).parent / "templates",
        engine=JinjaTemplateEngine,
    ),
    static_files_config=[
        StaticFilesConfig(
            path="/static",
            directories=[Path(__file__).parent.parent / "static"],
        )
    ],
)
