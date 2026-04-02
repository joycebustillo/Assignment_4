from rest_framework import serializers
from .models import Article, JobPosting

class ArticleSerializer(serializers.ModelSerializer):
    content = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'is_premium', 'source', 'created_at']
        # fileds = '__all__'

    def get_content(self, obj):
        request = self.context.get('request')
        
        # If public, show content
        if not obj.is_premium:
            return obj.content
            
        # If premium, check authentication and subscription
        if request and request.user.is_authenticated:
            # Safely check if profile exists and has subscription
            if hasattr(request.user, 'userprofile') and request.user.userprofile.has_active_subscription:
                return obj.content
                
        # Fallback for unauthorized/unsubscribed users
        return "🔒 This is premium content. Please subscribe to read the full article."


class JobPostingSerializer(serializers.ModelSerializer):
    company_name = serializers.SerializerMethodField()
    salary_range = serializers.SerializerMethodField()
    application_link = serializers.SerializerMethodField()

    class Meta:
        model = JobPosting
        fields = ['id', 'title', 'description', 'location', 'company_name', 
                  'salary_range', 'application_link', 'created_at']

    def get_company_name(self, obj):
        return self._get_masked_field(obj.company_name)

    def get_salary_range(self, obj):
        return self._get_masked_field(obj.salary_range)

    def get_application_link(self, obj):
        return self._get_masked_field(obj.application_link)

    def _get_masked_field(self, field_value):
        """
        Masks sensitive fields based on user authentication and membership tier.
        Returns the actual value for Premium users, mask for others.
        """
        request = self.context.get('request')
        
        # If no request context, mask the field
        if not request:
            return "🔒 Premium Feature"
        
        # If user is not authenticated, mask the field
        if not request.user.is_authenticated:
            return "🔒 Premium Feature"
        
        # If user is authenticated, check membership tier
        if hasattr(request.user, 'userprofile'):
            user_profile = request.user.userprofile
            if user_profile.membership_tier == 'premium':
                return field_value
        
        # Default: mask the field for basic users or users without profile
        return "🔒 Premium Feature"