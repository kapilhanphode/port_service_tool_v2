from rest_framework.renderers import JSONRenderer

class CustomRenderer(JSONRenderer):

    def render(self, data, accepted_media_type=None, renderer_context=None):
        response = renderer_context.get("response")

        if response is None:
            return super().render(data, accepted_media_type, renderer_context)

        # For any error (4xx, 5xx), pass the status code and detail correctly
        if response.status_code >= 400:
            return super().render({
                "success": False,
                "message": data.get("detail", "Error"),
                "error": data
            }, accepted_media_type, renderer_context)

        # Normal 2xx responses
        view = renderer_context.get("view")
        action_messages = {
            "list": "Data fetched successfully",
            "retrieve": "Details fetched successfully",
            "create": "Created successfully",
            "update": "Updated successfully",
            "partial_update": "Updated successfully",
            "destroy": "Deleted successfully",
        }
        message = action_messages.get(getattr(view, "action", ""), "")

        formatted_data = data if isinstance(data, dict) else {"data": data}

        return super().render({
            "success": True,
            "message": message,
            **formatted_data
        }, accepted_media_type, renderer_context)