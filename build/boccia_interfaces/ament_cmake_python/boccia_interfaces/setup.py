from setuptools import find_packages
from setuptools import setup

setup(
  name='boccia_interfaces',
  version='0.1.0',
  packages=find_packages(
      include=('boccia_interfaces', 'boccia_interfaces.*')),
)
