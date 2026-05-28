
import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RagApiService } from '../../services/rag-api.service';

type PresetType = 'default' | 'academic' | 'concise' | 'kids';

@Component({
  selector: 'app-settings',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './settings.component.html',
  styleUrl: './settings.component.css',
})
export class SettingsComponent {
  systemPrompt =
    'You are a helpful document Q&A assistant. Answer using only the provided context.';

  status = '';
  activePreset: PresetType = 'default';
  saving = false;

  constructor(private api: RagApiService) {}

  applyPrompt() {
    const prompt = this.systemPrompt.trim();

    if (!prompt) {
      this.status = '❌ System prompt cannot be empty.';
      return;
    }

    this.saving = true;
    this.status = '';

    this.api.setSystemPrompt(prompt).subscribe({
      next: () => {
        this.status = '✅ System prompt applied successfully.';
        this.saving = false;
      },
      error: (err) => {
        this.status = `❌ Error: ${err.error?.detail ?? err.message}`;
        this.saving = false;
      },
    });
  }

  setAcademic() {
    this.activePreset = 'academic';
    this.systemPrompt =
      'You are an academic assistant. Give detailed, structured answers based only on the retrieved documents. Use clear sections, careful terminology, and avoid unsupported claims.';
  }

  setConcise() {
    this.activePreset = 'concise';
    this.systemPrompt =
      'Answer concisely using only the retrieved context. Keep the response short, direct, and avoid unnecessary explanation.';
  }

  setKidsFriendly() {
    this.activePreset = 'kids';
    this.systemPrompt =
      'Explain the answer simply, like you are talking to a child, using only the retrieved context. Use easy words and friendly examples.';
  }

  resetDefault() {
    this.activePreset = 'default';
    this.systemPrompt =
      'You are a helpful document Q&A assistant. Answer using only the provided context.';
  }

  promptLength(): number {
    return this.systemPrompt.trim().length;
  }
}