.PHONY: build clean help

IMAGE_NAME ?= frameview-chart
DOCKER_DIR := docker

help:
	@echo "FrameView FPS Chart Generator - Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make build    - Build the Docker image"
	@echo "  make clean    - Remove the Docker image"
	@echo "  make help     - Show this help message"

build:
	@echo "Building Docker image '$(IMAGE_NAME)'..."
	docker build -t $(IMAGE_NAME) $(DOCKER_DIR)
	@echo "✓ Docker image built successfully"

clean:
	@echo "Removing Docker image '$(IMAGE_NAME)'..."
	docker rmi $(IMAGE_NAME) || true
	@echo "✓ Docker image removed"
