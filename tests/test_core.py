"""Tests for core ADG/ADV encoding functionality."""

from pathlib import Path

import pytest

from ableton_device_creator.core import decode_adg, encode_adg


class TestDecodeAdg:
    """Tests for decode_adg function."""

    def test_decode_valid_adg(self, tmp_path: Path) -> None:
        """Test decoding a valid ADG file."""
        template = Path("templates/input_rack.adg")
        if not template.exists():
            pytest.skip("Template file not found")

        result = decode_adg(template)
        assert result is not None
        # Result can be str or bytes depending on implementation
        if isinstance(result, bytes):
            assert b"Ableton" in result or b"<" in result
        else:
            assert "Ableton" in result or "<" in result

    def test_decode_nonexistent_file(self) -> None:
        """Test decoding a non-existent file raises error."""
        with pytest.raises((FileNotFoundError, OSError)):
            decode_adg(Path("nonexistent.adg"))


class TestEncodeAdg:
    """Tests for encode_adg function."""

    def test_roundtrip(self, tmp_path: Path) -> None:
        """Test that encoding and decoding produces same content."""
        template = Path("templates/input_rack.adg")
        if not template.exists():
            pytest.skip("Template file not found")

        # Decode original
        original_xml = decode_adg(template)

        # Encode to new file
        output = tmp_path / "test_output.adg"
        encode_adg(original_xml, output)

        # Decode new file
        roundtrip_xml = decode_adg(output)

        # Compare
        assert original_xml == roundtrip_xml


class TestIntegration:
    """Integration tests requiring template files."""

    @pytest.mark.integration
    def test_template_files_exist(self) -> None:
        """Verify required template files exist."""
        templates = [
            Path("templates/input_rack.adg"),
            Path("templates/sampler-rack.adg"),
            Path("templates/simpler-template.adv"),
        ]
        for template in templates:
            assert template.exists(), f"Missing template: {template}"
