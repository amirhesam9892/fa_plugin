from setuptools import setup, find_packages

setup(
    name="tutor-custom-fa-middleware",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[],
    entry_points={
        "tutor.plugin.v1": ["custom_fa_middleware = custom_fa_middleware.hooks"]
    },
)