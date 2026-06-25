.PHONY: install build-rootfs setup-kvm boot-vm run lint

install:
	python3 -m pip install -r requirements.txt

build-rootfs:
	chmod +x rootfs/build_rootfs.sh
	./rootfs/build_rootfs.sh

setup-kvm:
	chmod +x scripts/setup_kvm.sh
	./scripts/setup_kvm.sh

create-tap:
	chmod +x scripts/create_tap.sh
	./scripts/create_tap.sh

boot-vm:
	chmod +x scripts/boot_vm.sh
	./scripts/boot_vm.sh

run:
	uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
