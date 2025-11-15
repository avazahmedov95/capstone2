from io import BytesIO
from PIL import Image
from logging_config import get_logger

logger = get_logger()

def save_thumbnail(img_bytes, transcript):
    logger.debug("Creating and saving thumbnail")
    image_thumb = Image.open(BytesIO(img_bytes)).resize((150, 150))
    thumb_buf = BytesIO()
    image_thumb.save(thumb_buf, format="PNG")
    return {
        "transcript": transcript,
        "style": "Generated Image",
        "thumbnail": thumb_buf.getvalue()
    }
