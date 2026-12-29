import requests
import argparse


def parse_input():

    parser = argparse.ArgumentParser(
        description="Send a message using POST"
    )

    # ที่อยู่เว็บไซต์ปลายทาง
    parser.add_argument(
        "--address",
        required=True,
        help="URL of the receiver"
    )

    # ชื่อผู้ส่ง
    parser.add_argument(
        "--name",
        required=True,
        help="Name of the sender"
    )

    # ข้อความที่ต้องการส่ง
    parser.add_argument(
        "--message",
        "--msg",
        required=True,
        help="Message to send"
    )

    args = parser.parse_args()

    return args


if __name__ == "__main__":

    args = parse_input()

    myobj = {
        "name": args.name,
        "msg": args.message
    }

    try:

        response = requests.post(
            args.address,
            json=myobj,
            timeout=10
        )

        response.raise_for_status()

        print("ส่งข้อความสำเร็จ")
        print("ผู้ส่ง:", args.name)
        print("ข้อความ:", args.message)
        print("ปลายทาง:", args.address)
        print("Server response:", response.text)

    except requests.exceptions.RequestException as error:

        print("ส่งข้อความไม่สำเร็จ")
        print(error)