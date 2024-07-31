FROM amazon/aws-lambda-python:3.8

RUN yum -y install gcc gcc-c++

COPY requirements.txt ./
RUN python3.8 -m pip install -r requirements.txt

COPY model model
COPY app.py ./

# RUN chmod 644 $(find . -type f)
# RUN chmod 755 $(find . -type d)


CMD ["app.lambda_handler"]
