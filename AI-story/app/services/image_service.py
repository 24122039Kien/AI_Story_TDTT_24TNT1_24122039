from __future__ import annotations

from app.ai.providers.image_base import (
    BaseImageProvider,
    ImageGenerationRequest,
    ImageGenerationResponse,
)


class ImageService:
    def __init__(self, provider: BaseImageProvider | None = None):
        self.provider = provider

    def generate_scene_image(
        self,
        scene_description: str,
        style: str = "fantasy",
        size: str = "1024x1024",
    ) -> ImageGenerationResponse:
        if self.provider is None:
            raise ValueError("Chưa cấu hình image provider.")

        request = ImageGenerationRequest(
            prompt=scene_description,
            style=style,
            size=size,
        )
        return self.provider.generate_image(request)