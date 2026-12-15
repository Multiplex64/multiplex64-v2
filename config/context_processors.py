

def canonical_url(request):
    return {
        'CANONICAL_URL': request.build_absolute_uri(request.path)
    }