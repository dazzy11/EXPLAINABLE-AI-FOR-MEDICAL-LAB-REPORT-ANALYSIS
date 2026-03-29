import base64

async def process_image(file):

    image_bytes = await file.read()

    encoded = base64.b64encode(image_bytes).decode("utf-8")

    return encoded