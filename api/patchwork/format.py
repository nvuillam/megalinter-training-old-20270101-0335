"""Text helpers for the reviewer suggestions."""
def format_reviewers( names ):
    """Return the names as a sentence fragment, such as 'ana, bo and cy'."""
    if len( names )<2 :
        return ''.join( names )
    return ', '.join(names[ :-1 ])+' and '+names[ -1 ]
