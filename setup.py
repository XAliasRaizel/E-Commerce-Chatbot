from setuptools import find_packages, setup

setup(
    name="Ecommercebot",
    version="0.0.1",
    author="aryan raj",
    author_email="aryan.ra4553@ineuron.ai",
    packages=find_packages(),
    install_requires=['langchain-astradb','langchain','langchain-google-genai','google-generativeai','datasets','pypdf','python-dotenv','flask']
)