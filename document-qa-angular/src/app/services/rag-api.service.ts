import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { AskResponse, StatsResponse, UploadResponse } from '../model/rag/models';

@Injectable({
  providedIn: 'root',
})
export class RagApiService {
  private baseUrl = 'http://localhost:8000';

  constructor(private http: HttpClient) {}

  // ask(question: string, useHyde: boolean) {
  //   return this.http.post<AskResponse>(`${this.baseUrl}/ask`, {
  //     question,
  //     use_hyde: useHyde,
  //   });
  // }

//   ask(question: string, useHyde: boolean, evaluate: boolean) {
//   return this.http.post<AskResponse>(`${this.baseUrl}/ask`, {
//     question,
//     use_hyde: useHyde,
//     evaluate,
//   });
// }
  ask(
    question: string,
    useHyde: boolean,
    evaluate: boolean,
    history: { role: string; content: string }[]
  ) {
    return this.http.post<AskResponse>(`${this.baseUrl}/ask`, {
      question,
      history,
      use_hyde: useHyde,
      evaluate,
      
      expected_keywords: [],
    });
  }
  upload(file: File) {
    const formData = new FormData();
    formData.append('file', file);

    return this.http.post<UploadResponse>(`${this.baseUrl}/upload`, formData);
  }

  getStats() {
    return this.http.get<StatsResponse>(`${this.baseUrl}/stats`);
  }

  clearDatabase() {
    return this.http.post<{ message: string }>(`${this.baseUrl}/clear`, {});
  }

  setSystemPrompt(prompt: string) {
    return this.http.post<{ message: string }>(
      `${this.baseUrl}/settings/system-prompt`,
      { prompt }
    );
  }
}




