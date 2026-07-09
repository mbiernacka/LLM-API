# 1. Use an official Python runtime as a parent image
FROM python:3.11-slim

# 2. Set the working directory in the container
WORKDIR /code

# 3. Copy the requirements file into the container at /code
COPY ./requirements.txt /code/requirements.txt

# 4. Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 5. Copy the current directory contents into the container at /code
COPY ./app /code/app

# 6. Make port 8000 available to the world outside this container
EXPOSE 8000

# 7. Command to run the application using uvicorn 
# It's 0.0.0.0 and not localhost because we want the server to be accessible from outside the container
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
