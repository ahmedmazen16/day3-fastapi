# Start from a small official Linux image that already has Python 3.13
FROM python:3.13-slim

# All following commands run inside /app in the container
WORKDIR /app

# Copy ONLY requirements first, so this slow step is cached between builds
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the rest of the code (changes often, so it comes last)
COPY . .

# Document that the app listens on port 8000
EXPOSE 8000

# The command that runs when the container starts
CMD ["fastapi", "run", "main.py", "--port", "8000"]
