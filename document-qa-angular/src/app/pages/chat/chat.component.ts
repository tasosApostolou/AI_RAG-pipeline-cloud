

import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RagApiService } from '../../services/rag-api.service';
import { Source } from '../../model/rag/models';

interface EvaluationResult {
  keyword_coverage?: number;
  relevance_score: number;
  faithfulness_score: number;
  overall: number;
  reasoning?: string;
}

interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
  sources?: Source[];
}

@Component({
  selector: 'app-chat',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './chat.component.html',
  styleUrl: './chat.component.css',
})
export class ChatComponent {
  question = '';

  useHyde = false;
  useEvaluation = false;

  loading = false;
  tokenInfo = '';

  latestEvaluation: EvaluationResult | null = null;

  messages: ChatMessage[] = [
    {
      role: 'assistant',
      content: '👋 Γεια! Ανέβασε ένα έγγραφο και ρώτα με ό,τι θέλεις.',
    },
  ];

  constructor(private api: RagApiService) {}

  sendQuestion() {
    const q = this.question.trim();

    if (!q || this.loading) return;

    // --------history-----
    const history = this.messages
    .filter((msg) => msg.content.trim())  
    .map((msg) => ({
      role: msg.role === 'assistant' ? 'assistant' : 'user',
      content: msg.content,
    }));  
    // -------------------

    this.messages.push({
      role: 'user',
      content: q,
    });
// ds
    this.question = '';
    this.loading = true;
    this.latestEvaluation = null;

    this.api.ask(q, this.useHyde, this.useEvaluation,history).subscribe({
      next: (res) => {
        this.messages.push({
          role: 'assistant',
          content: res.answer,
          sources: res.sources,
        });

        this.tokenInfo = res.token_info ?? '';

        this.latestEvaluation = this.useEvaluation
          ? res.evaluation ?? null
          : null;

        this.loading = false;
      },

      error: (err) => {
        this.messages.push({
          role: 'assistant',
          content: `❌ Error: ${err.error?.detail ?? err.message}`,
        });

        this.loading = false;
      },
    });
  }

  clearChat() {
    this.messages = [];
    this.tokenInfo = '';
    this.latestEvaluation = null;
  }

  scorePercent(value?: number): number {
    if (value === undefined || value === null) return 0;

    return Math.round((value / 5) * 100);
  }

  coveragePercent(value?: number): number {
    if (value === undefined || value === null) return 0;

    return Math.round(value * 100);
  }
}