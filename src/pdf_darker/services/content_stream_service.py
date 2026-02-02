"""Content transformation service implementation using Protocol pattern."""

import re

from ..core.models import ColorProcessingConfig
from ..core.models.content import ColorScale, ContentEncoding, FormatPrecision


class ContentStreamService:
    """Service for processing PDF content streams using regex-based color replacement."""

    def process(self, content: bytes, config: ColorProcessingConfig) -> bytes:
        """Process content bytes according to configuration."""
        return self.transform(content, config)

    def transform(self, content: bytes, config: ColorProcessingConfig) -> bytes:
        """Transform content according to business configuration."""
        try:
            content_str = content.decode(ContentEncoding.PDF_CONTENT)
        except UnicodeDecodeError:
            return content

        def replace_rgb(match: re.Match[str]) -> str:
            r, g, b, cmd = match.groups()
            r, g, b = float(r), float(g), float(b)

            if (r > ColorScale.SCALE_DETECTION_THRESHOLD or 
                g > ColorScale.SCALE_DETECTION_THRESHOLD or 
                b > ColorScale.SCALE_DETECTION_THRESHOLD):
                scale = ColorScale.RGB_8BIT_MAX
                r, g, b = r / ColorScale.RGB_8BIT_MAX, g / ColorScale.RGB_8BIT_MAX, b / ColorScale.RGB_8BIT_MAX
            else:
                scale = ColorScale.RGB_NORMALIZED_MAX

            if (r >= config.threshold and 
                g >= config.threshold and 
                b >= config.threshold):
                max_diff = max(abs(r-g), abs(g-b), abs(r-b))
                if max_diff < config.max_color_diff:
                    r, g, b = config.target, config.target, config.target

            if scale == ColorScale.RGB_8BIT_MAX:
                r, g, b = (
                    int(r * ColorScale.RGB_8BIT_MAX), 
                    int(g * ColorScale.RGB_8BIT_MAX), 
                    int(b * ColorScale.RGB_8BIT_MAX)
                )
                return f"{r} {g} {b} {cmd}"
            else:
                return f"{r:.{FormatPrecision.RGB_DECIMAL_PLACES}f} {g:.{FormatPrecision.RGB_DECIMAL_PLACES}f} {b:.{FormatPrecision.RGB_DECIMAL_PLACES}f} {cmd}"

        pattern = r'([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(RG|rg)'
        modified = re.sub(pattern, replace_rgb, content_str)

        return modified.encode(ContentEncoding.PDF_CONTENT)
