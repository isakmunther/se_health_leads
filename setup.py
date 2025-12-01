"""Setup configuration for se_health_leads."""

from setuptools import setup, find_packages

setup(
    name="se_health_leads",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "pandas>=2.0.0",
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "pydantic>=2.0.0",
        "pydantic-settings>=2.0.0",
        "typer>=0.9.0",
        "pytest>=7.4.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "se-health-leads=se_health_leads.cli:app",
        ],
    },
)

