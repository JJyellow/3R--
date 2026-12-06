FROM python:3.12-slim

# Set the working directory
WORKDIR /usr/app

# Copy and install requirements.txt file first as these are not likely to change
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy remaining files needed for installing the package
COPY setup.cfg pyproject.toml ./
RUN mkdir src
COPY src src/

# Install the package
RUN pip install --no-cache-dir .

EXPOSE 8080

# Run FastAPI server
CMD ["uvicorn", "practice1.api:app", "--host", "0.0.0.0", "--port", "8080"]