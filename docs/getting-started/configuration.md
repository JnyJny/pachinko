# Configuration

Pachinko - Automatic Folder Organizer uses Pydantic Settings for configuration management, which allows you to configure the application using environment variables, configuration files, or both.

## Environment Variables

You can configure pachinko using environment variables:

```bash
export PACHINKO_SETTING_NAME=value
pachinko [command]
```

## Configuration File

You can also use a configuration file. Create a `.env` file in your project directory:

```bash
# .env
PACHINKO_SETTING_NAME=value
```

## Available Settings

The following settings are available:

### Logging Settings

- `PACHINKO_LOG_LEVEL`: Set the logging level (default: INFO)
- `PACHINKO_LOG_FILE`: Path to log file (default: pachinko.log)
### Application Settings

Add your application-specific settings here.

## Priority Order

Settings are loaded in the following priority order (highest to lowest):

1. Environment variables
2. Configuration file (`.env`)
3. Default values

## Example

```bash
# Set log level to DEBUG
export PACHINKO_LOG_LEVEL=DEBUG

# Run the CLI
pachinko [command]
```

