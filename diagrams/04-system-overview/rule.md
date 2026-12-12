# Rule: System Overview

- Product name: **OpenAI-Scientist**. System Architecture và AI Research là **transition**: Data, Question & Hypothesis, Experiment Design đối chiếu code; Execution dùng target-state của brief Report 7. Deployment là **current-state của Compose production**, không phải xác nhận server đang chạy.
- Giữ style hiện có. System Architecture và Harness Core dùng layer stack: dải màu, số tầng bên trái, mũi tên dọc; kit chung ở `layer_diagram.py`. AI Research giữ helper `Figure`/`page`, palette và frame 1280 × 720 của bản HTML. Deployment giữ style UML phẳng trắng/đen. Không thêm note lên canvas.
- Nội dung kiến trúc theo Project, Workspace, Run, Links, Study Record, agent per Workspace, Skill Registry và sandbox kernel. Bảy luật toàn vẹn là enforcement trong code; Skill không thay enforcement. Không đồng nhất Workspace với một container engine.
- Deployment: service, image, network và volume phải có nguồn từ Compose. Ingress ngoài Compose phải phân biệt với container do Compose khai báo; mọi communication path ghi giao thức. Không thêm service target khi production chưa khai báo.
- Deployment dùng `«device»`, `«executionEnvironment»`, `«artifact»` trong hình chữ nhật phẳng, không dùng khối 3D.
- System Architecture: mọi mũi tên có nhãn động từ, không xuyên qua card. Các đường có attach point riêng và route vuông góc.
- Vai người dùng: Researcher, Project Manager, Reviewer, Tenant Admin, Platform Operator.
- Chỉ sửa file trong folder được giao; giữ file editable và source. Không đổi tên hoặc số page/tab; không sửa các bản v2/v3/Harness không nằm trong mapping report được README xác nhận.
- Rerun builder của hình bị sửa; chạy `xmllint --noout` trên mọi `.drawio` đã đổi và kiểm tra HTML/SVG phù hợp. Brief 2026-12-12 giao controller export PNG bằng draw.io: lượt này **không export PNG**. Ghi rõ nếu chưa kiểm render cuối; không báo XML check là render check.
- Nguồn, mapping report và các mismatch target/code được ghi ở [README.md](README.md). Không commit trong nhiệm vụ này.
