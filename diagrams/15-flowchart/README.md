# Experiment Design submission check

`Flowchart-Research-Pipeline.drawio` giữ tên file và page `Flowchart` để thay đúng vị trí ảnh hiện có của Report 7. Nội dung được thay bằng kiểm tra nộp Experiment Design; current-state theo code Design. Giữ hình bước bo góc, nhánh hình thoi, màu, font và nút kết thúc bullseye của bản cũ. Không thêm ghi chú trên canvas.

Luồng chính: phát triển thiết kế S1–S7 với Methodologist và Skeptic; kiểm quyết định và đầu vào hiện tại; S8 dry run trong sandbox khi cần, không đọc sealed holdout; S9 Critic kiểm Protocol hiện tại và người nghiên cứu trả lời; chặn nộp khi còn blocking findings; nộp cho Project Manager; Project Manager duyệt và khóa Protocol theo phiên bản/hash hoặc trả lại để sửa. Nhánh bị chặn kết thúc lượt kiểm hiện tại, không ngăn người nghiên cứu sửa và nộp lại.

Nguồn đã đối chiếu trong repo sản phẩm `logos`:

- `docs/workspace-architecture-review.md`: review S1–S7, dry run S8 và Critic/lock S9.
- `services/management/src/management/workspace/design/service.py`: ghép bằng chứng dry run và critique theo hash; blocker khi thiếu hoặc không hợp lệ.
- `services/management/src/management/workspace/design/routes.py`: `submit_design`, `start_dry_run`, `run_critique`, `approve_design`, `return_design`.
- `packages/design/src/logos_design/lifecycle.py`: `submit_problems`, hash khóa Protocol.
- `packages/design/src/logos_design/check.py`: `needs_dry_run`; dry run không bắt buộc với mọi dạng Protocol.

Sinh lại và kiểm XML:

```bash
python3 diagrams/15-flowchart/build_flowchart.py diagrams/15-flowchart/Flowchart-Research-Pipeline.drawio
xmllint --noout diagrams/15-flowchart/Flowchart-Research-Pipeline.drawio
```

Đợt cập nhật 2026-12-12 không đổi tên file/page và không xuất PNG theo brief. PNG hiện có chờ controller xuất lại bằng draw.io.

Validation đã đạt: builder chạy không lỗi và tái tạo cùng nội dung; `xmllint --noout`; ID/đầu nối hợp lệ; các node không chồng nhau; mỗi decision có guard và `[else]`; mọi nhánh tới bullseye final; `git diff --check`. Chưa xác nhận render cuối vì draw.io CLI không chạy được trong lượt kiểm Package (exit 134).
