from django.shortcuts import render, redirect

notes = [
    {"id": 1, "title": "Note title 1", "content": "Note content 1"},
    {"id": 2, "title": "Note title 2", "content": "Note content 2"},
]


def note_list(request):
    """Hiển thị danh sách ghi chú và xử lý thêm ghi chú mới."""
    error = None
    title = ""
    content = ""

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "").strip()

        if not title or not content:
            error = "Title và Content không được để trống."
        else:
            new_id = max((n["id"] for n in notes), default=0) + 1
            notes.append({"id": new_id, "title": title, "content": content})
            return redirect("note_list")

    return render(request, "notes/note_list.html", {
        "notes": notes,
        "error": error,
        "title": title,
        "content": content,
    })


def delete_note(request, note_id):
    """Xóa ghi chú theo id."""
    if request.method == "POST":
        notes[:] = [n for n in notes if n["id"] != note_id]
    return redirect("note_list")

# Create your views here.
