class ToolError(Exception):
    """A problem the model can fix. The message is sent back to it, so say what to do next."""


class NeedsLicense(ToolError):
    """The document sits behind the CMS license agreement and no token was supplied."""
