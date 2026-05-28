
import { Component } from '@angular/core';
import { RagApiService } from '../../services/rag-api.service';

@Component({
  selector: 'app-upload',
  standalone: true,
  templateUrl: './upload.component.html',
  styleUrl: './upload.component.css',
})
export class UploadComponent {
  selectedFile?: File;
  uploading = false;
  status = '';

  constructor(private api: RagApiService) {}

  onFileSelected(event: Event) {
    const input = event.target as HTMLInputElement;
    this.selectedFile = input.files?.[0];

    if (this.selectedFile) {
      this.status = `Selected: ${this.selectedFile.name}`;
    }
  }

  upload() {
    if (!this.selectedFile) {
      this.status = 'Please select a file first.';
      return;
    }

    this.uploading = true;
    this.status = '⏳ Uploading and indexing document...';

    this.api.upload(this.selectedFile).subscribe({
      next: (res) => {
        this.status = `✅ ${res.filename}: ${res.chunks} chunks added to the knowledge base.`;
        this.uploading = false;
      },
      error: (err) => {
        this.status = `❌ Upload error: ${err.error?.detail ?? err.message}`;
        this.uploading = false;
      },
    });
  }

  clearSelection() {
    this.selectedFile = undefined;
    this.status = '';
  }

  fileSize(): string {
    if (!this.selectedFile) return '';

    const sizeInKb = this.selectedFile.size / 1024;

    if (sizeInKb < 1024) {
      return `${sizeInKb.toFixed(1)} KB`;
    }

    return `${(sizeInKb / 1024).toFixed(2)} MB`;
  }
}