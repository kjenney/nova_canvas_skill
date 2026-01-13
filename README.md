# AWS Nova Canvas Skill

A Claude Code skill for generating brand-consistent images using Amazon Nova Canvas through AWS Bedrock.

## Features

- **Brand Consistency**: Configure your brand's visual style once, use it everywhere
- **8 Professional Styles**: From photorealism to 3D animation, choose the perfect style for your needs
- **Smart Presets**: Pre-configured dimensions for social media, web banners, and print
- **Reproducible Results**: Use seeds to recreate successful images
- **Batch Generation**: Create multiple variations in one command
- **Easy Configuration**: Simple JSON-based brand settings

## Available Styles

- **PHOTOREALISM**: Realistic photographic style for professional product shots and natural scenes
- **FLAT_VECTOR_ILLUSTRATION**: Clean, modern flat design for icons, infographics, and web assets
- **3D_ANIMATED_FAMILY_FILM**: Pixar/Disney-style 3D animation for playful, engaging content
- **SOFT_DIGITAL_PAINTING**: Artistic painterly style for emotional storytelling and premium branding
- **GRAPHIC_NOVEL_ILLUSTRATION**: Bold comic book style for marketing campaigns and editorial content
- **DESIGN_SKETCH**: Hand-drawn technical style for mockups and architectural concepts
- **MAXIMALISM**: Bold, vibrant style with rich details for luxury brands and fashion
- **MIDCENTURY_RETRO**: 1950s-60s vintage style for nostalgic campaigns

## Prerequisites

1. **AWS Account** with Amazon Bedrock access
2. **AWS CLI** configured with credentials:
   ```bash
   aws configure
   ```
3. **Python 3.8+** with boto3:
   ```bash
   pip install boto3
   ```
4. **Region Support**: Nova Canvas is available in:
   - US East (N. Virginia) - `us-east-1`
   - Asia Pacific (Tokyo) - `ap-northeast-1`
   - Europe (Ireland) - `eu-west-1`

## Installation

1. Clone or download this skill to your Claude Code skills directory
2. Install dependencies:
   ```bash
   pip install boto3
   ```
3. Configure your AWS credentials (if not already done):
   ```bash
   aws configure
   ```

## Quick Start

### Using the Skill in Claude Code

Invoke the skill in Claude Code:
```
/nova-canvas
```

Then tell Claude what image you want:
```
I need a product image of a sleek modern coffee maker on a kitchen counter
```

Claude will guide you through style selection, prompt refinement, and generation.

### Using the Python Script Directly

Generate a basic image:
```bash
python generate_image.py "A serene mountain landscape at sunset with golden hour lighting" --style PHOTOREALISM
```

Use a preset for social media:
```bash
python generate_image.py "Modern minimalist product photo of wireless earbuds" --preset social_media
```

Generate multiple variations:
```bash
python generate_image.py "Cozy coffee shop interior" --style SOFT_DIGITAL_PAINTING --num-images 3
```

List all available styles:
```bash
python generate_image.py --list-styles
```

List all presets:
```bash
python generate_image.py --list-presets
```

## Configuration

### Brand Configuration

Edit `brand_config.json` to set your brand defaults:

```json
{
  "brand": {
    "default_style": "PHOTOREALISM",
    "default_dimensions": {
      "width": 1024,
      "height": 1024
    },
    "style_guide": {
      "prompt_prefix": "Professional product photography,",
      "prompt_suffix": "high quality, detailed",
      "preferred_styles": ["PHOTOREALISM", "FLAT_VECTOR_ILLUSTRATION"]
    }
  }
}
```

**Configuration Options:**
- `default_style`: Your go-to visual style
- `default_dimensions`: Default image size
- `prompt_prefix`: Automatically prepended to all prompts
- `prompt_suffix`: Automatically appended to all prompts
- `preferred_styles`: Your brand's recommended styles

### AWS Configuration

Update the region in `brand_config.json` if needed:
```json
{
  "aws": {
    "region": "us-east-1",
    "model_id": "amazon.nova-canvas-v1:0"
  }
}
```

## Usage Examples

### Example 1: Social Media Post
```bash
python generate_image.py \
  "Happy diverse team collaborating in modern office space with natural lighting" \
  --style PHOTOREALISM \
  --preset social_media
```

### Example 2: Website Banner
```bash
python generate_image.py \
  "Abstract geometric pattern in blue and purple gradient" \
  --style FLAT_VECTOR_ILLUSTRATION \
  --preset banner
```

### Example 3: Product Mockup
```bash
python generate_image.py \
  "Smartphone displaying app interface, placed on wooden desk with coffee cup" \
  --style DESIGN_SKETCH \
  --width 1200 \
  --height 800
```

### Example 4: Brand Character
```bash
python generate_image.py \
  "Friendly robot mascot character waving, colorful and approachable" \
  --style 3D_ANIMATED_FAMILY_FILM \
  --preset portrait \
  --num-images 3
```

### Example 5: Reproducible Generation
```bash
# Generate an image with a specific seed
python generate_image.py "Mountain landscape" --style PHOTOREALISM --seed 42

# Regenerate the exact same image later
python generate_image.py "Mountain landscape" --style PHOTOREALISM --seed 42
```

## Command Line Options

```
python generate_image.py [prompt] [options]

Required:
  prompt                Text description of the image to generate

Optional:
  --style STYLE        Visual style (e.g., PHOTOREALISM, FLAT_VECTOR_ILLUSTRATION)
  --preset PRESET      Use preset dimensions (social_media, story, banner, portrait)
  --width WIDTH        Custom width in pixels
  --height HEIGHT      Custom height in pixels
  --seed SEED          Random seed for reproducibility (0-858,993,459)
  --num-images NUM     Number of images to generate (default: 1)
  --output-dir DIR     Output directory (default: outputs)
  --config PATH        Path to config file (default: brand_config.json)
  --list-styles        List all available styles and exit
  --list-presets       List all presets and exit
```

## Presets

| Preset | Dimensions | Use Case |
|--------|------------|----------|
| `social_media` | 1080×1080 | Instagram, Facebook posts |
| `story` | 1080×1920 | Instagram/Facebook Stories |
| `banner` | 1920×1080 | Website banners, YouTube thumbnails |
| `portrait` | 1024×1536 | Posters, print materials |

## Prompt Engineering Tips

### Good Prompts Are:
- **Specific**: "Silver laptop on a white desk" vs "laptop"
- **Descriptive**: Include colors, textures, lighting, mood
- **Clear**: Use straightforward language
- **Focused**: Don't pack too many concepts into one prompt

### Prompt Structure:
```
[Main Subject] + [Setting/Context] + [Lighting] + [Mood/Atmosphere] + [Quality/Details]
```

### Examples:
✅ **Good**: "A steaming cup of coffee on a rustic wooden table, morning light streaming through window, cozy atmosphere, photorealistic"

❌ **Weak**: "coffee cup"

✅ **Good**: "Modern minimalist living room with grey sofa, plants, and abstract art, bright natural lighting, clean aesthetic"

❌ **Weak**: "living room interior"

## Brand Consistency Tips

1. **Set Default Style**: Configure your brand's preferred style in `brand_config.json`
2. **Use Prompt Templates**: Add brand-specific prefixes/suffixes to maintain consistent language
3. **Leverage Seeds**: When you get a great result, note the seed to recreate similar images
4. **Create Style Guide**: Document which styles work best for different use cases in your brand
5. **Batch Generate**: Create multiple variations at once to choose the best fit

## Troubleshooting

### "Error: Configuration file not found"
Make sure `brand_config.json` exists in the same directory as `generate_image.py`.

### "NoCredentialsError: Unable to locate credentials"
Configure AWS credentials:
```bash
aws configure
```

### "Access denied" or "Resource not found"
1. Ensure Amazon Bedrock is enabled in your AWS account
2. Check that you're in a supported region (us-east-1, ap-northeast-1, eu-west-1)
3. Verify your IAM user has Bedrock permissions

### Images don't match expectations
- Try adding more specific details to your prompt
- Experiment with different styles
- Generate multiple images (2-3) and pick the best one
- Use the same seed with refined prompts to get similar but improved results

## Cost Considerations

Amazon Nova Canvas pricing (as of 2025):
- Check current pricing at: https://aws.amazon.com/bedrock/pricing/

Tips to optimize costs:
- Start with 1 image, generate more only if needed
- Use appropriate dimensions (larger = more expensive)
- Iterate on prompts before generating batches

## Examples Gallery

To see what each style can create, run:
```bash
# Generate samples of each style
for style in PHOTOREALISM FLAT_VECTOR_ILLUSTRATION 3D_ANIMATED_FAMILY_FILM; do
  python generate_image.py "A friendly robot assistant" --style $style --output-dir examples
done
```

## Resources

### Documentation
- [Amazon Nova Canvas User Guide](https://docs.aws.amazon.com/nova/latest/userguide/image-generation.html)
- [Bedrock API Reference](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-runtime_example_bedrock-runtime_InvokeModel_AmazonNovaImageGeneration_section.html)
- [Nova Canvas AI Service Card](https://docs.aws.amazon.com/ai/responsible-ai/nova-canvas/overview.html)

### Recent Updates
- [Virtual Try-On and Style Options (July 2025)](https://aws.amazon.com/blogs/aws/amazon-nova-canvas-update-virtual-try-on-and-style-options-now-available/)

## Contributing

To add new presets or enhance the skill:
1. Edit `brand_config.json` to add presets
2. Modify `generate_image.py` for new features
3. Update `prompt.md` to reflect new capabilities

## License

This skill is provided as-is for use with Claude Code and Amazon Nova Canvas.

## Support

For issues or questions:
- Check the [Troubleshooting](#troubleshooting) section
- Review AWS Bedrock documentation
- Ensure your AWS credentials and permissions are correct
