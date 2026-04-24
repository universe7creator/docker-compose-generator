#!/usr/bin/env python3
"""
Docker Compose Generator CLI
Generate production-ready docker-compose.yml files for any stack.
"""

import argparse
import os
import sys
from typing import Dict, List, Optional

TEMPLATES = {
    "web": {
        "name": "Full-Stack Web Application",
        "services": ["nginx", "app", "postgres", "redis"],
        "description": "Complete web stack with reverse proxy, app server, database, and cache"
    },
    "mern": {
        "name": "MERN Stack",
        "services": ["mongo", "backend", "frontend"],
        "description": "MongoDB + Express + React + Node.js"
    },
    "mean": {
        "name": "MEAN Stack",
        "services": ["mongo", "backend", "frontend"],
        "description": "MongoDB + Express + Angular + Node.js"
    },
    "django": {
        "name": "Django + PostgreSQL",
        "services": ["django", "postgres", "redis"],
        "description": "Django web framework with PostgreSQL and Redis"
    },
    "rails": {
        "name": "Ruby on Rails + PostgreSQL",
        "services": ["rails", "postgres", "redis"],
        "description": "Rails application with PostgreSQL database"
    },
    "laravel": {
        "name": "Laravel + MySQL",
        "services": ["laravel", "mysql", "redis"],
        "description": "PHP Laravel with MySQL and Redis"
    },
    "wordpress": {
        "name": "WordPress + MySQL",
        "services": ["wordpress", "mysql"],
        "description": "WordPress CMS with MySQL database"
    },
    "ghost": {
        "name": "Ghost CMS",
        "services": ["ghost", "mysql"],
        "description": "Ghost blogging platform with MySQL"
    },
    "nextjs": {
        "name": "Next.js Full Stack",
        "services": ["nextjs", "postgres", "redis"],
        "description": "Next.js with PostgreSQL and Redis cache"
    },
    "monitoring": {
        "name": "Monitoring Stack",
        "services": ["prometheus", "grafana"],
        "description": "Complete monitoring with Prometheus and Grafana"
    }
}

SERVICE_DEFINITIONS = {
    "nginx": """  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
    depends_on:
      - app
    restart: unless-stopped""",

    "app": """  app:
    build: .
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgres://user:pass@postgres:5432/app
      - REDIS_URL=redis://redis:6379
    depends_on:
      - postgres
      - redis
    restart: unless-stopped""",

    "backend": """  backend:
    build: ./backend
    environment:
      - NODE_ENV=production
      - DATABASE_URL=mongodb://mongo:27017/app
      - PORT=3000
    ports:
      - "3000:3000"
    depends_on:
      - mongo
    restart: unless-stopped""",

    "frontend": """  frontend:
    build: ./frontend
    ports:
      - "3001:80"
    depends_on:
      - backend
    restart: unless-stopped""",

    "postgres": """  postgres:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=changeme
      - POSTGRES_DB=app
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped""",

    "mysql": """  mysql:
    image: mysql:8.0
    environment:
      - MYSQL_ROOT_PASSWORD=rootpass
      - MYSQL_DATABASE=app
      - MYSQL_USER=user
      - MYSQL_PASSWORD=pass
    volumes:
      - mysql_data:/var/lib/mysql
    ports:
      - "3306:3306"
    restart: unless-stopped""",

    "mongo": """  mongo:
    image: mongo:6
    environment:
      - MONGO_INITDB_ROOT_USERNAME=admin
      - MONGO_INITDB_ROOT_PASSWORD=changeme
    volumes:
      - mongo_data:/data/db
    ports:
      - "27017:27017"
    restart: unless-stopped""",

    "redis": """  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"
    restart: unless-stopped""",

    "django": """  django:
    build: .
    command: gunicorn myapp.wsgi:application --bind 0.0.0.0:8000
    environment:
      - DEBUG=0
      - DATABASE_URL=postgres://user:changeme@postgres:5432/app
      - SECRET_KEY=changeme
    volumes:
      - static_volume:/app/staticfiles
    depends_on:
      - postgres
    restart: unless-stopped""",

    "rails": """  rails:
    build: .
    command: bundle exec rails server -b 0.0.0.0
    environment:
      - RAILS_ENV=production
      - DATABASE_URL=postgres://user:changeme@postgres:5432/app
      - SECRET_KEY_BASE=changeme
    depends_on:
      - postgres
    ports:
      - "3000:3000"
    restart: unless-stopped""",

    "laravel": """  laravel:
    build: .
    environment:
      - APP_ENV=production
      - APP_KEY=changeme
      - DB_CONNECTION=mysql
      - DB_HOST=mysql
      - DB_DATABASE=app
      - DB_USERNAME=user
      - DB_PASSWORD=pass
    depends_on:
      - mysql
    restart: unless-stopped""",

    "wordpress": """  wordpress:
    image: wordpress:latest
    ports:
      - "8080:80"
    environment:
      - WORDPRESS_DB_HOST=mysql
      - WORDPRESS_DB_USER=wordpress
      - WORDPRESS_DB_PASSWORD=wordpress
      - WORDPRESS_DB_NAME=wordpress
    volumes:
      - wordpress_data:/var/www/html
    depends_on:
      - mysql
    restart: unless-stopped""",

    "ghost": """  ghost:
    image: ghost:5-alpine
    ports:
      - "2368:2368"
    environment:
      - database__client=mysql
      - database__connection__host=mysql
      - database__connection__user=ghost
      - database__connection__password=ghost
      - database__connection__database=ghost
      - url=http://localhost:2368
    volumes:
      - ghost_data:/var/lib/ghost/content
    depends_on:
      - mysql
    restart: unless-stopped""",

    "nextjs": """  nextjs:
    build: .
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgres://user:changeme@postgres:5432/app
      - NEXTAUTH_SECRET=changeme
    ports:
      - "3000:3000"
    depends_on:
      - postgres
    restart: unless-stopped""",

    "prometheus": """  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
    restart: unless-stopped""",

    "grafana": """  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana_data:/var/lib/grafana
    depends_on:
      - prometheus
    restart: unless-stopped"""
}

VOLUME_DEFINITIONS = {
    "postgres": "postgres_data:",
    "mysql": "mysql_data:",
    "mongo": "mongo_data:",
    "redis": "redis_data:",
    "wordpress": "wordpress_data:",
    "ghost": "ghost_data:",
    "django": "static_volume:",
    "prometheus": "prometheus_data:",
    "grafana": "grafana_data:"
}

def list_templates():
    """List all available templates."""
    print("\\n📋 Available Docker Compose Templates\\n")
    print(f"{'Template':<15} {'Name':<30} {'Services':<30}")
    print("-" * 80)
    for key, template in TEMPLATES.items():
        services = ", ".join(template["services"])
        print(f"{key:<15} {template['name']:<30} {services:<30}")
    print()

def generate_compose(template_key: str, output_path: str = "docker-compose.yml") -> str:
    """Generate docker-compose.yml for a given template."""
    if template_key not in TEMPLATES:
        print(f"❌ Unknown template: {template_key}")
        print(f"Run with --list to see available templates")
        sys.exit(1)
    
    template = TEMPLATES[template_key]
    services = template["services"]
    
    # Build compose file
    lines = ["version: '3.8'\n", "services:"]
    
    for service in services:
        if service in SERVICE_DEFINITIONS:
            lines.append(SERVICE_DEFINITIONS[service])
    
    # Add volumes section
    volumes = set()
    for service in services:
        if service in VOLUME_DEFINITIONS:
            volumes.add(VOLUME_DEFINITIONS[service])
    
    if volumes:
        lines.append("\nvolumes:")
        for vol in sorted(volumes):
            lines.append(f"  {vol}")
    
    compose_content = "\n".join(lines)
    
    # Write to file
    with open(output_path, 'w') as f:
        f.write(compose_content)
    
    return compose_content

def interactive_mode():
    """Interactive mode for generating compose files."""
    print("🐳 Docker Compose Generator\n")
    list_templates()
    
    template_key = input("Enter template name: ").strip().lower()
    
    if template_key not in TEMPLATES:
        print(f"❌ Unknown template: {template_key}")
        sys.exit(1)
    
    output_path = input("Output file [docker-compose.yml]: ").strip()
    if not output_path:
        output_path = "docker-compose.yml"
    
    generate_compose(template_key, output_path)
    
    template = TEMPLATES[template_key]
    print(f"\n✅ Generated {output_path}")
    print(f"   Template: {template['name']}")
    print(f"   Services: {', '.join(template['services'])}")
    print(f"\n🚀 Run: docker-compose up -d")

def main():
    parser = argparse.ArgumentParser(
        description="Generate production-ready docker-compose.yml files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --list                    # List all templates
  %(prog)s --template mern           # Generate MERN stack compose file
  %(prog)s --template web --output prod.yml
  %(prog)s --interactive             # Interactive mode
        """
    )
    
    parser.add_argument('--list', '-l', action='store_true',
                        help='List all available templates')
    parser.add_argument('--template', '-t', type=str,
                        help='Template to generate')
    parser.add_argument('--output', '-o', type=str, default='docker-compose.yml',
                        help='Output file path (default: docker-compose.yml)')
    parser.add_argument('--interactive', '-i', action='store_true',
                        help='Interactive mode')
    
    args = parser.parse_args()
    
    if args.list:
        list_templates()
    elif args.interactive:
        interactive_mode()
    elif args.template:
        content = generate_compose(args.template, args.output)
        template = TEMPLATES[args.template]
        print(f"✅ Generated {args.output}")
        print(f"   Template: {template['name']}")
        print(f"   Services: {', '.join(template['services'])}")
        print(f"\n🚀 Run: docker-compose up -d")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()