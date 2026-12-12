"""This module provides version and author information."""

# MIT License
#
# Copyright (c) 2022 - 2026 Andreas Merkle (web@blue-andi.de)
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

################################################################################
# Imports
################################################################################
import importlib.metadata as meta
from email.utils import parseaddr
import os
import sys
import tomllib

################################################################################
# Variables
################################################################################

__version__ = "???"
__author__ = "???"
__email__ = "???"
__repository__ = "???"
__license__ = "???"

################################################################################
# Classes
################################################################################

################################################################################
# Functions
################################################################################


def resource_path(relative_path: str) -> str:
    """Get the absolute path to a packaged resource.

    Args:
        relative_path: Path relative to the package resource directory.

    Returns:
        Absolute path to the resource.
    """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        # pylint: disable=protected-access
        # pylint: disable=no-member
        base_path = sys._MEIPASS
    except Exception:  # pylint: disable=broad-except
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def init_from_metadata() -> tuple[str, str, str, str, str]:
    """Initialize dunders from importlib.metadata
    Requires that the package was installed.

    Returns:
        Tuple containing version, author, email, repository URL, and license.
    """

    my_metadata = meta.metadata('pyHexDump')
    author_email = my_metadata.get('Author-email') or ""
    author_name, email_address = parseaddr(author_email)
    project_urls = my_metadata.get_all('Project-URL', [])
    repository = next((url.partition(',')[2].strip() for url in project_urls
                       if url.partition(',')[0].strip().lower() in {'repository', 'source'}), "")

    return \
        my_metadata.get('Version') or "???",\
        my_metadata.get('Author') or author_name or "???",\
        email_address or author_email,\
        repository or my_metadata.get('Home-page') or "???",\
        my_metadata.get('License') or my_metadata.get('License-Expression') or "???"

def init_from_toml() -> tuple[str, str, str, str, str]:
    """Initialize dunders from pypackage.toml file

    Tried if package wasn't installed.

    Returns:
        Tuple containing version, author, email, repository URL, and license.
    """

    toml_file = resource_path("pyproject.toml")
    with open(toml_file, "rb") as toml_stream:
        data = tomllib.load(toml_stream)

    return \
        data["project"]["version"],\
        data["project"]["authors"][0]["name"],\
        data["project"]["authors"][0]["email"],\
        data["project"]["urls"]["repository"],\
        data["project"]["license"]["text"]

################################################################################
# Main
################################################################################

try:
    __version__, __author__, __email__, __repository__, __license__ = init_from_metadata()

except meta.PackageNotFoundError:
    __version__, __author__, __email__, __repository__, __license__ = init_from_toml()
