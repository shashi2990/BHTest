# Safe test operation

Use approved web environments and synthetic test inputs. The URL assertion now fails on incorrect navigation instead of merely printing a warning. Browser cleanup is guaranteed after navigation errors. Generated reports, logs and local IDE databases should not be published; the ignore rules protect future untracked files, not existing history.

The Dockerfile uses legacy browser installation and driver download steps; review and modernize them separately before relying on Docker CI. PR checks compile source only and do not browse third-party websites.
