import frappe


@frappe.whitelist(methods=["POST"])
def new(image_id: str):
	snapshot_doc: Snapshot = frappe.new_doc("Snapshot")
	snapshot_doc.disk = image_id
	snapshot_doc.save()

	snapshot_doc.take_image()

	return snapshot_doc


def create_disk_from_snapshot(self, size: int) -> str:
	disk_doc: Disk = frappe.new_doc("Disk")
	disk_doc.from_snapshot = True
	disk_doc.snapshot = self.name
	disk_doc.size = size
	disk_doc.save()

	return disk_doc.name
