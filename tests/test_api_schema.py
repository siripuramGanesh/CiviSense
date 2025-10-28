from services.api.app import ImageInput

def test_image_input_schema():
    ex = ImageInput(image_b64=None, image_url="http://example.com/img.jpg")
    assert ex.image_url is not None
