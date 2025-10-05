from setuptools import setup, find_packages

setup(
    name = 'mypackage',
    version = '0.1',
    packages=find_packages(exclude=['tests*']),
    license= 'MIT',
    description ='EDSA example python package',
    install_requires = ['numpy'],
    url = 'https://github.com/pioskeff/mypackage',
    author = 'Pio Skeff',
    author_email= 'pioskeff17@gmail.com'
)