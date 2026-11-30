from litellm.integrations.custom_logger import CustomLogger

class MistralRequestHandler(CustomLogger):

    async def async_pre_call_hook(
        self, user_api_key_dict, cache, data, call_type
    ):
        if "mistral" in data.get("model", "").lower():

            for message in data.get("messages", []):
                reasoning = message.pop("reasoning", None)

                # if reasoning:
                #     data["reasoning_effort"] = reasoning

        return data


proxy_handler = MistralRequestHandler()
