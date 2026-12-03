NGINX wiki
==========

.. image:: https://github.com/pasquale12/nginx-wiki/actions/workflows/docs.yml/badge.svg
    :target: https://github.com/pasquale12/nginx-wiki/actions/workflows/docs.yml

This is the source repository for the new NGINX wiki. It is written in reStructuredText format as intended to be compiled into HTML using `Sphinx Documentation Generator <http://sphinx-doc.org/>`_.

Compiling
---------

Use Python 3.12 and GNU Make to build the documentation. On Windows, run
these commands in WSL. From the repository root, create a virtual environment
and install the Python dependencies (including the MyST Markdown parser and the
theme's jQuery support):

.. code-block:: bash

   $ python3.12 -m venv .venv
   $ . .venv/bin/activate
   $ python -m pip install --upgrade pip==26.2.0
   $ python -m pip install -r requirements.txt
   $ python -m pip check
   $ make dirhtml

The direct dependency versions in ``requirements.txt`` are pinned to the tested
build environment. GitHub Actions runs the same install and build on pull
requests and pushes. The build treats Sphinx warnings as errors.

The HTML output is stored in the ``build/dirhtml`` directory. You can view this any way you desire, a very easy way to do it is to use NGINX. The build system can execute NGINX using:

.. code-block:: bash

   $ make serve

Or if you have NGINX in a non-standard path (for example ``/opt/nginx/``) you can point to the path of the NGINX binary with:

.. code-block:: bash

   $ NGINX_PATH=/opt/nginx/sbin make serve

NGINX will be started on loopback (127.0.0.1) port 8080 so you can view the wiki by browsing to http://localhost:8080/

When you are done, **CTRL-C** will exit NGINX.

Docker preview
--------------

With Docker Engine or Docker Desktop and Compose v2 installed, run from the
repository root:

.. code-block:: bash

   $ docker compose up --build -d

Open http://localhost:8080/. The container runs as a non-root user with a
read-only root filesystem, no Linux capabilities, and a loopback-only host
port. Stop it with ``docker compose down``. Build only reviewed sources;
this is a local preview, not production hosting.

Security
--------

Use trusted source files only: Sphinx extensions and configuration execute Python
code during the build. Do not build unreviewed content or run the preview as
root. The preview is not a production server. The security workflows audit Python dependencies and scan code and available
Git history; they are not a complete security audit.
See ``SECURITY.md`` for limitations.

Contributing
------------

We welcome edits and additions to this wiki. To find out more about how to do this please see out `Submitting Contributions <https://github.com/nginxinc/nginx-wiki/blob/master/source/contributing/github.rst>`_ page. If you spot any problems please file a `GitHub Issue <https://github.com/nginxinc/nginx-wiki/issues>`_.

If you have any questions or require any help with this wiki please use the `NGINX Mailing List <http://mailman.nginx.org/mailman/listinfo/nginx>`_.
