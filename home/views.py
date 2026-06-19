from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView, ListView, DetailView

from .forms import ContactForm
from .models import Profile, Services, Portfolio, JobModel, Comments, CommentsType, BlogModel


class HomeView(TemplateView):
    template_name = 'home/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = Profile.objects.get(name='admin')
        context['services'] = Services.objects.all().order_by('-created_date')[:6]
        context['portfolio'] = Portfolio.objects.all().order_by('-created_date')[:4]
        context['jobs'] = JobModel.objects.all().order_by('-created_date')[:2]
        context['blogs'] = BlogModel.objects.all().order_by('-created_date')[:4]
        context['comments_a'] = Comments.objects.filter(type=CommentsType.type_a.value)
        context['comments_b'] = Comments.objects.filter(type=CommentsType.type_b.value)
        return context


class ContactView(FormView):
    template_name = 'home/index.html'
    form_class = ContactForm
    success_url = reverse_lazy('home:index')

    def form_valid(self, form):
        form.save()
        return JsonResponse({'success': True, 'message': 'پیام شما با موفقیت ارسال شد'})

    def form_invalid(self, form):
        errors = {}
        for field, error_list in form.errors.items():
            errors[field] = str(error_list[0])
        return JsonResponse({'success': False, 'errors': errors}, status=400)


class AboutView(TemplateView):
    template_name = 'home/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = Services.objects.all()
        context['profile'] = Profile.objects.get(name='admin')
        return context


class ServiceView(ListView):
    model = Services
    template_name = 'home/service.html'
    context_object_name = 'services'
    paginate_by = 6

    def get_queryset(self):
        return Services.objects.all().order_by('-created_date')


class PortfolioView(ListView):
    template_name = 'home/portfolio.html'

    model = Portfolio
    context_object_name = 'portfolio'
    paginate_by = 4

    def get_queryset(self):
        return Portfolio.objects.all().order_by('-created_date')


class BlogView(ListView):
    template_name = 'home/blog.html'

    model = BlogModel
    context_object_name = 'blogs'
    paginate_by = 6

    def get_queryset(self):
        return BlogModel.objects.all().order_by('-created_date')


class ContactMeView(FormView):
    template_name = 'home/contact-me.html'

    form_class = ContactForm
    success_url = reverse_lazy('home:contact-me')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = Profile.objects.get(name='admin')
        return context

    def form_valid(self, form):
        form.save()
        return JsonResponse({'success': True, 'message': 'پیام شما با موفقیت ارسال شد و به زودی با شما تماس گرفته خواهد شد'})

    def form_invalid(self, form):
        errors = {}
        for field, error_list in form.errors.items():
            errors[field] = str(error_list[0])
        return JsonResponse({'success': False, 'errors': errors}, status=400)


class BlogDetailView(DetailView):
    template_name = 'home/blog-detail.html'

    model = BlogModel
    context_object_name = 'blog'


class ServiceDetailView(DetailView):
    template_name = 'home/service-details.html'

    model = Services
    context_object_name = 'service'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = Services.objects.all().order_by('-created_date')[:6]
        return context


class PortfolioDetailView(DetailView):
    template_name = 'home/portfolio-detail.html'

    model = Portfolio
    context_object_name = 'portfolio'

