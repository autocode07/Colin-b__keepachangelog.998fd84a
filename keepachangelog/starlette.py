from starlette.applications import Starlette
from starlette.responses import JSONResponse

from keepachangelog._changelog import to_dict


def add_changelog_endpoint(app: Starlette, changelog_path: str):
    """
    Create /changelog: Changelog endpoint parsing https://keepachangelog.com/en/1.0.0/

    :param app: The ASGI application.
    :param changelog_path: Path to CHANGELOG.md.
    """
    async def changelog_handler(request):
        try:
            with open(changelog_path, 'r', encoding='utf-8') as f:
                changelog_content = f.read()
            changelog_dict = to_dict(changelog_content)
            return JSONResponse(changelog_dict)
        except FileNotFoundError:
            return JSONResponse({"error": "Changelog file not found"}, status_code=404)
        except Exception as e:
            return JSONResponse({"error": f"Error reading changelog: {str(e)}"}, status_code=500)
    
    app.add_route("/changelog", changelog_handler, methods=["GET"])
