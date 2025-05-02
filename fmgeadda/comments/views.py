from rest_framework import viewsets
from .models import Comment
from .serializers import CommentSerializer

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def get_queryset(self):
        blog_id = self.request.query_params.get('blog_id')
        if blog_id:
            return Comment.objects.filter(blog__id=blog_id, approved=True)
        return super().get_queryset()
