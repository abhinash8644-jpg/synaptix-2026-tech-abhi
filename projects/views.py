from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Project, Application
from .serializers import ProjectSerializer, ApplicationSerializer
from .services.scoring import calculate_score
from .services.fairness import adjust_fairness
from .services.explainability import generate_explanation
from utils.permissions import IsCompany, IsStudent


class ProjectCreateView(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsCompany]

    def perform_create(self, serializer):
        serializer.save(company=self.request.user)


class ApplyProjectView(generics.CreateAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated, IsStudent]

    def perform_create(self, serializer):
        student = self.request.user
        project = serializer.validated_data['project']

        score = calculate_score(student.skills, project.required_skills)
        fairness_score = adjust_fairness(score)
        explanation = generate_explanation(student.skills, project.required_skills)

        serializer.save(
            student=student,
            score=score,
            fairness_score=fairness_score,
            explanation=explanation
        )