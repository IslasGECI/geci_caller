FROM python:3.11
WORKDIR /workdir
COPY . .
RUN pip install --upgrade pip && pip install \
    black \
    flake8 \
    geci-test-tools \
    mutmut \
    mypy \
    pillow \
    pylint \
    pytest \
    pytest-cov

RUN make install
