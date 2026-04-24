# Docker Compose Generator CLI

Generate production-ready docker-compose.yml files for any tech stack in seconds.

## Features

- **10 Built-in Templates**: MERN, MEAN, Django, Rails, Laravel, WordPress, Ghost, Next.js, and more
- **Production Ready**: Includes proper restart policies, volume mounts, and environment variables
- **Interactive Mode**: Guided setup for beginners
- **Quick Generation**: One-command compose file creation

## Installation

```bash
# Download
curl -O https://raw.githubusercontent.com/yourusername/docker-compose-generator/main/docker_compose_generator.py

# Make executable
chmod +x docker_compose_generator.py

# Optional: Add to PATH
mv docker_compose_generator.py /usr/local/bin/dcompose-gen
```

## Usage

### List Available Templates

```bash
python docker_compose_generator.py --list
```

### Generate a Compose File

```bash
# MERN Stack
python docker_compose_generator.py --template mern

# Django + PostgreSQL
python docker_compose_generator.py --template django --output docker-compose.yml

# WordPress
python docker_compose_generator.py --template wordpress -o wp-compose.yml
```

### Interactive Mode

```bash
python docker_compose_generator.py --interactive
```

## Available Templates

| Template | Services | Description |
|----------|----------|-------------|
| `web` | nginx, app, postgres, redis | Full-stack web application |
| `mern` | mongo, backend, frontend | MongoDB + Express + React + Node |
| `mean` | mongo, backend, frontend | MongoDB + Express + Angular + Node |
| `django` | django, postgres, redis | Django web framework |
| `rails` | rails, postgres, redis | Ruby on Rails |
| `laravel` | laravel, mysql, redis | PHP Laravel |
| `wordpress` | wordpress, mysql | WordPress CMS |
| `ghost` | ghost, mysql | Ghost blogging platform |
| `nextjs` | nextjs, postgres, redis | Next.js full stack |
| `monitoring` | prometheus, grafana | Monitoring stack |

## Example Output

```yaml
version: '3.8'

services:
  mongo:
    image: mongo:6
    environment:
      - MONGO_INITDB_ROOT_USERNAME=admin
      - MONGO_INITDB_ROOT_PASSWORD=changeme
    volumes:
      - mongo_data:/data/db
    ports:
      - "27017:27017"
    restart: unless-stopped

  backend:
    build: ./backend
    environment:
      - NODE_ENV=production
      - DATABASE_URL=mongodb://mongo:27017/app
      - PORT=3000
    ports:
      - "3000:3000"
    depends_on:
      - mongo
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports:
      - "3001:80"
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  mongo_data:
```

## Pricing

- **Single License**: $9
- **Team License (5 users)**: $29
- **Enterprise License**: $99

## Requirements

- Python 3.7+
- Docker & Docker Compose (to run generated files)

## License

MIT License - See LICENSE file
