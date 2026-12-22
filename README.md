## Layout

```
.
  index.html
  prompts/
    {Module}_system_prompt.txt
    {Module}_user_prompt.txt
  skills/
    manifest.json
    sound/*.md
    music/*.md
    speech/*.md
```

After editing files under `prompts/` or `skills/`, refresh the inlined copy used by anonymous hosts:

```
python3 embed_demo_data.py
```
