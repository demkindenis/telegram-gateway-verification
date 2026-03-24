import os

from telegram_gateway_verification import (
    TelegramGatewayAPIError,
    TelegramGatewayClient,
    TelegramGatewayHTTPError,
    TelegramGatewayValidationError,
)

# You can get your token here: https://gateway.telegram.org/account/api
TELEGRAM_GATEWAY_TOKEN = "AAHFDgAAnljF171-UdEEF3uyw2JSBNZ00p0o8s7yC7c4Wg"  # This is just an example (it doesn't work)


def main() -> None:
    api_token = os.getenv("TELEGRAM_GATEWAY_TOKEN") or TELEGRAM_GATEWAY_TOKEN
    if not api_token:
        raise RuntimeError(
            "Set TELEGRAM_GATEWAY_TOKEN or put token into TELEGRAM_GATEWAY_TOKEN constant."
        )

    client = TelegramGatewayClient(api_token=api_token)
    result = client.send_verification_message(
        phone_number="+79998887766",
        code_length=6,
        ttl=60,
    )
    print("Verification request sent")
    print(f"request_id: {result.request_id}")
    print(f"phone_number: {result.phone_number}")
    print(f"request_cost: {result.request_cost}")


if __name__ == "__main__":
    try:
        main()
    except (
        TelegramGatewayValidationError,
        TelegramGatewayAPIError,
        TelegramGatewayHTTPError,
        RuntimeError,
    ) as exc:
        print(f"Error: {exc}")
