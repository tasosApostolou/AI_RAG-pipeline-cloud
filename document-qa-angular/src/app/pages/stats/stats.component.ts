
import { Component, OnInit } from '@angular/core';
import { RagApiService } from '../../services/rag-api.service';
import { StatsResponse } from '../../model/rag/models';

@Component({
  selector: 'app-stats',
  standalone: true,
  templateUrl: './stats.component.html',
  styleUrl: './stats.component.css',
})
export class StatsComponent implements OnInit {
  stats?: StatsResponse;
  status = '';
  loading = false;

  constructor(private api: RagApiService) {}

  ngOnInit(): void {
    this.loadStats();
  }

  loadStats(): void {
    this.loading = true;

    this.api.getStats().subscribe({
      next: (res) => {
        this.stats = res;
        this.status = '';
        this.loading = false;
      },
      error: (err) => {
        this.status = `❌ Error: ${err.error?.detail ?? err.message}`;
        this.loading = false;
      },
    });
  }

  clearDatabase(): void {
    this.loading = true;

    this.api.clearDatabase().subscribe({
      next: (res) => {
        this.status = res.message;
        this.loadStats();
      },
      error: (err) => {
        this.status = `❌ Error: ${err.error?.detail ?? err.message}`;
        this.loading = false;
      },
    });
  }
}