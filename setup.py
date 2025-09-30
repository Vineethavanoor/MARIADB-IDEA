from setuptools import setup, find_packages

setup(
    name="ipymariadb",
    version="0.1.0",
    description="Lightweight MariaDB magics for IPython/Jupyter + examples",
    packages=find_packages(),
    install_requires=[
        "mariadb>=1.1.0",
        "pandas>=1.5.0",
        "ipython>=7.0",
        "sqlalchemy>=1.4"
    ],
    entry_points={}
)
