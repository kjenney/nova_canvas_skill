# Nova Canvas Examples & Inspiration

This file contains example prompts and use cases to help you get started with Amazon Nova Canvas.

## Product Photography

### Tech Products
```bash
python generate_image.py \
  "Sleek silver smartphone on minimalist white marble surface, soft studio lighting from above, product photography style" \
  --style PHOTOREALISM \
  --width 1200 --height 1200

python generate_image.py \
  "Modern wireless headphones on wooden desk, warm afternoon sunlight, tech product showcase" \
  --style PHOTOREALISM \
  --preset social_media
```

### Food & Beverage
```bash
python generate_image.py \
  "Artisan coffee cup with latte art, steam rising, on rustic wooden table with coffee beans scattered around" \
  --style PHOTOREALISM \
  --preset social_media

python generate_image.py \
  "Gourmet burger with fresh ingredients, close-up food photography, professional kitchen background" \
  --style PHOTOREALISM \
  --width 1920 --height 1080
```

## Marketing & Branding

### Social Media Content
```bash
# Instagram post
python generate_image.py \
  "Minimalist workspace with laptop, succulent plant, and coffee mug, bright and airy aesthetic" \
  --style PHOTOREALISM \
  --preset social_media

# Instagram story
python generate_image.py \
  "Bold motivational quote visualization with abstract geometric shapes in brand colors" \
  --style FLAT_VECTOR_ILLUSTRATION \
  --preset story
```

### Website Assets
```bash
# Hero banner
python generate_image.py \
  "Modern tech startup office with diverse team collaborating, bright natural lighting, professional atmosphere" \
  --style PHOTOREALISM \
  --preset banner

# Icon set
python generate_image.py \
  "Set of minimalist business icons in flat design style, clean lines, consistent style" \
  --style FLAT_VECTOR_ILLUSTRATION \
  --width 1024 --height 1024
```

## Artistic & Creative

### Illustrations
```bash
# Character design
python generate_image.py \
  "Friendly robot mascot with expressive eyes, waving hello, colorful and approachable personality" \
  --style 3D_ANIMATED_FAMILY_FILM \
  --preset portrait

# Fantasy scene
python generate_image.py \
  "Magical forest with glowing mushrooms and fireflies, ethereal atmosphere, dreamlike quality" \
  --style SOFT_DIGITAL_PAINTING \
  --width 1920 --height 1080
```

### Editorial Content
```bash
python generate_image.py \
  "Superhero figure standing on city rooftop at night, dramatic lighting, comic book style" \
  --style GRAPHIC_NOVEL_ILLUSTRATION \
  --preset portrait

python generate_image.py \
  "Retro diner scene from the 1950s with checkered floor and chrome details, vintage americana" \
  --style MIDCENTURY_RETRO \
  --preset banner
```

## Business & Professional

### Presentation Graphics
```bash
python generate_image.py \
  "Abstract data visualization with connected nodes and flowing lines, tech and innovation concept" \
  --style FLAT_VECTOR_ILLUSTRATION \
  --preset banner

python generate_image.py \
  "Professional handshake in modern office, business partnership concept" \
  --style PHOTOREALISM \
  --width 1920 --height 1080
```

### Infographics
```bash
python generate_image.py \
  "Clean infographic layout showing growth and progress, modern flat design with charts" \
  --style FLAT_VECTOR_ILLUSTRATION \
  --width 1080 --height 1920
```

## Architecture & Design

### Interior Design
```bash
python generate_image.py \
  "Modern living room with mid-century furniture, natural wood tones, plants, and natural light" \
  --style PHOTOREALISM \
  --preset banner

python generate_image.py \
  "Cozy reading nook with floor-to-ceiling windows, comfortable chair, and warm lighting" \
  --style SOFT_DIGITAL_PAINTING \
  --width 1024 --height 1536
```

### Architectural Concepts
```bash
python generate_image.py \
  "Modern sustainable home exterior with solar panels and green walls, architectural sketch style" \
  --style DESIGN_SKETCH \
  --preset portrait

python generate_image.py \
  "Futuristic office building with glass facade and organic curves, architectural rendering" \
  --style PHOTOREALISM \
  --preset banner
```

## Fashion & Lifestyle

### Fashion Content
```bash
python generate_image.py \
  "Elegant minimalist fashion outfit on mannequin, clean white background, product photography" \
  --style PHOTOREALISM \
  --preset portrait

python generate_image.py \
  "Bold fashion illustration with maximalist patterns and vibrant colors" \
  --style MAXIMALISM \
  --width 1080 --height 1920
```

### Lifestyle Imagery
```bash
python generate_image.py \
  "Peaceful yoga session in bright modern studio with plants and natural light" \
  --style PHOTOREALISM \
  --preset social_media

python generate_image.py \
  "Cozy home workspace setup with laptop, books, and warm lighting, hygge aesthetic" \
  --style SOFT_DIGITAL_PAINTING \
  --preset social_media
```

## Seasonal & Event Content

### Holiday Themes
```bash
python generate_image.py \
  "Festive winter holiday scene with decorated tree and warm fireplace, cozy atmosphere" \
  --style PHOTOREALISM \
  --preset banner

python generate_image.py \
  "Summer beach scene with umbrella and surfboard, bright sunny day, vacation vibes" \
  --style FLAT_VECTOR_ILLUSTRATION \
  --preset social_media
```

## Tips for Each Style

### PHOTOREALISM
- Specify lighting conditions (natural, studio, golden hour, etc.)
- Mention camera angles (close-up, wide shot, eye-level, etc.)
- Include material details (wood, metal, fabric, etc.)
- Reference photography terms (depth of field, bokeh, etc.)

### FLAT_VECTOR_ILLUSTRATION
- Keep compositions simple and clean
- Mention specific color schemes
- Reference geometric shapes
- Use terms like "minimal," "modern," "clean lines"

### 3D_ANIMATED_FAMILY_FILM
- Focus on character personality and expressions
- Use playful, engaging language
- Mention bright, vibrant colors
- Think Pixar/Disney aesthetic

### SOFT_DIGITAL_PAINTING
- Emphasize mood and atmosphere
- Mention painterly qualities, brushstrokes
- Use emotional, descriptive language
- Reference lighting and color harmony

### GRAPHIC_NOVEL_ILLUSTRATION
- Think in terms of dramatic scenes
- Mention bold lines and strong contrast
- Reference comic book panels and composition
- Use action-oriented language

### DESIGN_SKETCH
- Include technical details
- Mention annotation-style elements
- Reference hand-drawn qualities
- Use architectural/design terminology

### MAXIMALISM
- Embrace bold, rich details
- Mention patterns, textures, layers
- Use words like "ornate," "luxurious," "elaborate"
- Don't hold back on descriptions

### MIDCENTURY_RETRO
- Reference 1950s-60s aesthetic
- Mention period-specific elements
- Use vintage color palettes
- Include retro design elements

## Prompt Templates

### Product Photography Template
```
[Product name] on [surface/background], [lighting description], [style descriptors], [mood/atmosphere]
```

### Scene Template
```
[Main subject/action] in [location/setting], [time of day/lighting], [mood/atmosphere], [additional details]
```

### Character Template
```
[Character description] with [distinctive features], [action/pose], [personality traits], [visual style]
```

### Abstract Template
```
[Concept/theme] represented by [visual elements], [color scheme], [composition style], [mood]
```

## Batch Generation for Variations

When you need multiple options:
```bash
# Generate 3 variations with different seeds
python generate_image.py "your prompt here" --style PHOTOREALISM --num-images 3

# Or use different seeds explicitly
for seed in 42 123 456; do
  python generate_image.py "your prompt" --style PHOTOREALISM --seed $seed
done
```

## A/B Testing Styles

Try the same prompt with different styles:
```bash
PROMPT="Modern coffee shop interior with natural lighting"

python generate_image.py "$PROMPT" --style PHOTOREALISM --output-dir comparison
python generate_image.py "$PROMPT" --style SOFT_DIGITAL_PAINTING --output-dir comparison
python generate_image.py "$PROMPT" --style DESIGN_SKETCH --output-dir comparison
```

## Building a Style Library

Create a reference collection:
```bash
mkdir -p style_references

for style in PHOTOREALISM FLAT_VECTOR_ILLUSTRATION 3D_ANIMATED_FAMILY_FILM SOFT_DIGITAL_PAINTING; do
  python generate_image.py \
    "Professional brand mascot character, friendly and approachable" \
    --style $style \
    --output-dir style_references
done
```

This creates a visual reference showing how each style interprets the same concept.
