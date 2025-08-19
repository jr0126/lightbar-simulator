# Use the official Python image as the base image
FROM python:3.8

# Set environment variables
ENV PYTHONUNBUFFERED 1

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt /app/

# Copy the Flask app code into the container at /app
COPY . /app/

# Install required dependencies
RUN pip install -r requirements.txt

# Expose the port on which the Flask app will run
EXPOSE 5000
EXPOSE 10002
# Command to run the Flask app when the container starts
CMD ["python", "simulator_lightbars_flashe.py"]

