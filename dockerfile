FROM python

SHELL ["/bin/bash","-c"]

RUN groupadd hadoop && useradd -g hadoop hduser

USER hduser

RUN id

WORKDIR /app

RUN echo "this a test file" > file1.txt

RUN cat file1.txt