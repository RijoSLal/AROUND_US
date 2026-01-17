# Sentiment Analysis Service

This folder contains files to setup sentimental analysis server

## Prerequisites

- Docker installed on your system.

## Setup

### 1. Create Environment File
Create a file named `.env` in your working directory with the following content:

```
KEY=your_api_key_here  # Replace with your actual API key (e.g. any text)
MAX=10                # Maximum number of texts to process or token limit (adjust as needed)
```

This file will be passed to the Docker container to configure the application.

### 2. Pull Docker Image
Pull the pre-built Docker image from Docker Hub:

```
docker pull rijoslal/around_us:around_us 
```

## Usage

### Running the Container
Run the Docker container, passing the `.env` file for environment variables:

```
docker run --env-file .env rijoslal/around_us:around_us
```

- The application will start and listen to local host

  ```
  http://0.0.0.0:8000/docs
  ```
  Make prediction using UI or curl and make sure to wait till 'Application startup complete' log shows up


## Configuration Details
- **KEY**: Required for authenticating with external APIs used in sentiment analysis.
- **MAX**: Limits the batch size or input length to prevent overload set it to 10.

## Contributing
Feel free to fork and submit pull requests for improvements.
