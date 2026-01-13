#!/usr/bin/env python3
"""
Amazon Nova Canvas Image Generation Script
Generates images using AWS Bedrock and Amazon Nova Canvas
"""

import boto3
import json
import base64
import argparse
import sys
from pathlib import Path
from datetime import datetime


class NovaCanvasGenerator:
    def __init__(self, config_path="brand_config.json"):
        """Initialize the Nova Canvas generator with configuration"""
        self.config = self._load_config(config_path)
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=self.config["aws"]["region"]
        )
        self.model_id = self.config["aws"]["model_id"]

    def _load_config(self, config_path):
        """Load brand configuration from JSON file"""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: Configuration file '{config_path}' not found.", file=sys.stderr)
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in configuration file: {e}", file=sys.stderr)
            sys.exit(1)

    def generate_image(
        self,
        prompt,
        style=None,
        width=None,
        height=None,
        seed=None,
        num_images=1,
        output_dir="outputs",
        preset=None
    ):
        """
        Generate an image using Amazon Nova Canvas

        Args:
            prompt: Text description of the image to generate
            style: Visual style (e.g., "PHOTOREALISM", "3D_ANIMATED_FAMILY_FILM")
            width: Image width in pixels
            height: Image height in pixels
            seed: Random seed for reproducibility (0-858,993,459)
            num_images: Number of images to generate (default: 1)
            output_dir: Directory to save generated images
            preset: Preset configuration (e.g., "social_media", "banner")

        Returns:
            List of paths to generated image files
        """
        # Apply preset if specified
        if preset and preset in self.config["presets"]:
            preset_config = self.config["presets"][preset]
            width = width or preset_config["width"]
            height = height or preset_config["height"]
            print(f"Using preset '{preset}': {preset_config['description']}")

        # Apply brand defaults
        brand = self.config["brand"]
        style = style or brand["default_style"]
        width = width or brand["default_dimensions"]["width"]
        height = height or brand["default_dimensions"]["height"]
        quality = brand["default_quality"]

        # Apply brand prompt enhancements
        style_guide = brand.get("style_guide", {})
        if style_guide.get("prompt_prefix"):
            prompt = f"{style_guide['prompt_prefix']} {prompt}"
        if style_guide.get("prompt_suffix"):
            prompt = f"{prompt} {style_guide['prompt_suffix']}"

        # Validate style
        if style and style not in self.config["available_styles"]:
            print(f"Warning: Style '{style}' not in available styles. Using anyway.", file=sys.stderr)

        # Build request payload
        request_payload = {
            "taskType": "TEXT_IMAGE",
            "textToImageParams": {
                "text": prompt
            },
            "imageGenerationConfig": {
                "quality": quality,
                "width": width,
                "height": height,
                "numberOfImages": num_images
            }
        }

        # Add optional style parameter
        if style:
            request_payload["textToImageParams"]["style"] = style

        # Add optional seed parameter
        if seed is not None:
            request_payload["imageGenerationConfig"]["seed"] = seed

        print(f"\nGenerating {num_images} image(s)...")
        print(f"Prompt: {prompt}")
        print(f"Style: {style}")
        print(f"Dimensions: {width}x{height}")
        if seed:
            print(f"Seed: {seed}")

        try:
            # Invoke the model
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(request_payload)
            )

            # Parse response
            response_body = json.loads(response["body"].read())
            images = response_body.get("images", [])

            if not images:
                print("Error: No images returned from API", file=sys.stderr)
                return []

            # Save images
            output_path = Path(output_dir)
            output_path.mkdir(exist_ok=True)

            saved_paths = []
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            for idx, base64_image in enumerate(images):
                # Decode base64 image
                image_data = base64.b64decode(base64_image)

                # Generate filename
                filename = f"nova_canvas_{timestamp}_{idx+1}.png"
                filepath = output_path / filename

                # Save image
                with open(filepath, 'wb') as f:
                    f.write(image_data)

                saved_paths.append(str(filepath))
                print(f"✓ Saved: {filepath}")

            return saved_paths

        except Exception as e:
            print(f"Error generating image: {e}", file=sys.stderr)
            return []

    def list_styles(self):
        """List all available styles with descriptions"""
        print("\n=== Available Styles ===\n")
        for style_name, style_info in self.config["available_styles"].items():
            print(f"{style_name}")
            print(f"  Description: {style_info['description']}")
            print(f"  Use cases: {', '.join(style_info['use_cases'])}")
            print()

    def list_presets(self):
        """List all available presets"""
        print("\n=== Available Presets ===\n")
        for preset_name, preset_info in self.config["presets"].items():
            print(f"{preset_name}")
            print(f"  {preset_info['description']}")
            print(f"  Dimensions: {preset_info['width']}x{preset_info['height']}")
            print()


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Amazon Nova Canvas with brand consistency"
    )
    parser.add_argument(
        "prompt",
        nargs="?",
        help="Text description of the image to generate"
    )
    parser.add_argument(
        "--style",
        help="Visual style (e.g., PHOTOREALISM, 3D_ANIMATED_FAMILY_FILM)"
    )
    parser.add_argument(
        "--width",
        type=int,
        help="Image width in pixels"
    )
    parser.add_argument(
        "--height",
        type=int,
        help="Image height in pixels"
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="Random seed for reproducibility (0-858,993,459)"
    )
    parser.add_argument(
        "--num-images",
        type=int,
        default=1,
        help="Number of images to generate (default: 1)"
    )
    parser.add_argument(
        "--output-dir",
        default="outputs",
        help="Directory to save generated images (default: outputs)"
    )
    parser.add_argument(
        "--preset",
        help="Use a preset configuration (social_media, story, banner, portrait)"
    )
    parser.add_argument(
        "--list-styles",
        action="store_true",
        help="List all available styles and exit"
    )
    parser.add_argument(
        "--list-presets",
        action="store_true",
        help="List all available presets and exit"
    )
    parser.add_argument(
        "--config",
        default="brand_config.json",
        help="Path to brand configuration file (default: brand_config.json)"
    )

    args = parser.parse_args()

    # Initialize generator
    generator = NovaCanvasGenerator(config_path=args.config)

    # Handle list commands
    if args.list_styles:
        generator.list_styles()
        return

    if args.list_presets:
        generator.list_presets()
        return

    # Require prompt for image generation
    if not args.prompt:
        parser.error("prompt is required for image generation")

    # Generate image
    paths = generator.generate_image(
        prompt=args.prompt,
        style=args.style,
        width=args.width,
        height=args.height,
        seed=args.seed,
        num_images=args.num_images,
        output_dir=args.output_dir,
        preset=args.preset
    )

    if paths:
        print(f"\n✓ Successfully generated {len(paths)} image(s)")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
