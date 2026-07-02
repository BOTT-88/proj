import subprocess

image_name = "my-python-app:latest"

result = subprocess.run(
    ["docker", "build", "-t", image_name, "."],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("Docker image built successfully!")
    print(result.stdout)
else:
    print("Failed to build image.")
    print(result.stderr)