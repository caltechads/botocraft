"""
Shared pytest configuration.

Building botocore clients (which the code generator and many tests do) needs a
region, but never makes a network call.  Developer machines usually get one
from ``AWS_PROFILE``/``AWS_REGION``; CI has neither, so provide a default.
"""

import os

#: Region used when the environment does not already specify one.
os.environ.setdefault("AWS_DEFAULT_REGION", "us-east-1")
