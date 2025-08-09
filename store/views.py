from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Book
from .forms import BookForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q

# Admin check
class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

# ListView with search, pagination, ordering
class BookListView(ListView):
    model = Book
    paginate_by = 5
    context_object_name = 'books'
    template_name = 'store/book_list.html'

    def get_queryset(self):
        query = self.request.GET.get('q')
        ordering = self.request.GET.get('ordering', 'title')
        queryset = Book.objects.all().order_by(ordering)
        if query:
            queryset = queryset.filter(Q(title__icontains=query) | Q(author__name__icontains=query))
        return queryset

# DetailView with discount context
class BookDetailView(DetailView):
    model = Book
    template_name = 'store/book_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        book = self.get_object()
        context['discount_price'] = book.get_discount_price()
        return context

# Admin-only create/update/delete
class BookCreateView(AdminRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'store/book_form.html'
    success_url = reverse_lazy('book-list')

class BookUpdateView(AdminRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'store/book_form.html'
    success_url = reverse_lazy('book-list')

class BookDeleteView(AdminRequiredMixin, DeleteView):
    model = Book
    template_name = 'store/book_confirm_delete.html'
    success_url = reverse_lazy('book-list')
