# Examples

This page provides practical examples of using Pachinko - Automatic Folder Organizer.

## Basic Usage

### Getting Help

```bash
# Show main help
pachinko --help

# Show help for a specific command
pachinko [command] --help
```

### Check Version

```bash
pachinko --version
```

## Advanced Usage

### Using with Different Log Levels

```bash
# Run with debug logging
pachinko --log-level DEBUG [command]

# Run with minimal logging
pachinko --log-level ERROR [command]
```

### Using with Configuration

```bash
# Set configuration via environment variables
export PACHINKO_SETTING_NAME=value
pachinko [command]

# Or create a .env file
echo "PACHINKO_SETTING_NAME=value" > .env
pachinko [command]
```
## Common Workflows

### Example Workflow 1

```bash
# Step 1: Initialize
pachinko init

# Step 2: Process
pachinko process --input file.txt

# Step 3: Output
pachinko output --format json
```

### Example Workflow 2

```bash
# One-liner example
pachinko process --input file.txt --output result.txt --verbose
```

## Error Handling Examples

### Common Errors

```bash
# File not found
pachinko process --input nonexistent.txt
# Error: Input file 'nonexistent.txt' not found

# Invalid option
pachinko --invalid-option
# Error: No such option: --invalid-option
```

### Debugging

```bash
# Run with debug logging to troubleshoot
pachinko --log-level DEBUG process --input file.txt
```

## Integration Examples

### Use in Scripts

```bash
#!/bin/bash
set -e

# Check if pachinko is installed
if ! command -v pachinko &> /dev/null; then
    echo "pachinko is not installed"
    exit 1
fi

# Run the command
pachinko process --input "$1" --output "$2"
echo "Processing complete"
```

### Use with Make

```makefile
.PHONY: process
process:
	pachinko process --input input.txt --output output.txt

.PHONY: clean
clean:
	rm -f output.txt pachinko.log
```

## Performance Tips

- Use appropriate log levels in production
- Process files in batches when possible
- Use configuration files for repeated settings

## Next Steps

- Learn more about the [API Reference](../reference/)
- Check out the [Contributing Guide](../contributing.md)
- Visit the [GitHub repository](https://github.com/JnyJny/pachinko)