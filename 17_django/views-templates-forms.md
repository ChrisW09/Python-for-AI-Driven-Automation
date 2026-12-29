# Views, templates & forms

> Chapter 5 of [Module 17 — Django for AI Web Apps](README.md).

## URLs → views

`churnscope/urls.py` delegates to the app, which maps paths to view functions (`scoring/urls.py`):

```python
app_name = "scoring"
urlpatterns = [
    path("", views.index, name="index"),
    path("api/score", views.api_score, name="api_score"),
]
```

Named routes (`name="index"`) let templates and tests refer to URLs without hard-coding them (`reverse("scoring:index")`).

## Views = request → response

A **view** takes a `request` and returns a response. The form view (`scoring/views.py`, simplified):

```python
def index(request):
    result = None
    if request.method == "POST":
        form = ChurnForm(request.POST)
        if form.is_valid():
            p = churn_probability(**form.cleaned_data)      # call the model
            result = {"probability": p, "will_churn": p >= THRESHOLD}
            Prediction.objects.create(**form.cleaned_data, **result)  # log it
    else:
        form = ChurnForm()
    return render(request, "scoring/form.html", {"form": form, "result": result})
```

`render(request, template, context)` is the workhorse: it fills the template with the context dict and returns an `HttpResponse`.

> ⚠️ **The reload trap.** ChurnScope shows the result directly after the POST. If the user reloads the page, the browser sends the form again, and the same prediction is logged twice. Real apps answer a successful POST with a **redirect** (`return redirect("scoring:history")`): after that, a reload only repeats a harmless GET. This pattern is called *Post/Redirect/Get*. If you build it into ChurnScope, one test goes red, and rightly so: `test_form_post_logs_prediction` expects status 200, and a redirect answers with 302. Change the test together with the view.

## Forms = validation you don't write twice

A **form** declares fields once and gets validation, error messages, and HTML rendering for free (`scoring/forms.py`):

```python
class ChurnForm(forms.Form):
    tenure_months   = forms.IntegerField(min_value=0, max_value=120, initial=6)
    monthly_charges = forms.FloatField(min_value=0, initial=70.0)
    support_tickets = forms.IntegerField(min_value=0, max_value=50, initial=2)
    contract        = forms.ChoiceField(choices=CONTRACT_CHOICES)
```

`form.is_valid()` runs every rule and populates `form.cleaned_data` with typed, trusted values — so your view (and your model) never see a raw string where they expect an int.

The "don't write twice" part is literal in ChurnScope: the HTML view binds the form to `request.POST`, and the JSON API ([Chapter 7](serving-a-model.md#a-json-api)) binds the *same* form to the parsed request body. One set of rules guards both doors, so a negative tenure or an unknown contract is rejected the same way whichever door it arrives through.

## Templates = HTML with holes

Templates live in `scoring/templates/scoring/`. They use `{{ variables }}` and `{% tags %}`:

```html
<form method="post">
  {% csrf_token %}        {# Django's CSRF protection, one tag #}
  {{ form.as_p }}         {# renders every field, with labels + errors #}
  <button type="submit">Score</button>
</form>
{% if result %}
  <p>Churn probability: <b>{{ result.probability|floatformat:2 }}</b></p>
{% endif %}
```

`{% csrf_token %}` is mandatory on POST forms — it's the anti-forgery protection Django gives you by default.

Two more pieces of template shorthand worth knowing: `{{ form.as_p }}` renders every form field wrapped in `<p>` tags, complete with its label and any validation errors — one tag instead of hand-writing the HTML for each field. And `|floatformat:2` is a **template filter**: it takes the value on its left and formats it, here rounding the probability to 2 decimal places. Filters chain with `|`, like a Unix pipe.
