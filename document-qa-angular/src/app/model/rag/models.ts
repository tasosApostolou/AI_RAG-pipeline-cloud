export interface Source {
  source: string;
  page?: number;
  score?: number;
  chunk: string;
}

export interface AskResponse {
  answer: string;
  sources: Source[];
  token_info?: string;
  hypothetical_doc?: string;
  evaluation?: {
  keyword_coverage?: number;
  relevance_score: number;
  faithfulness_score: number;
  overall: number;
  reasoning?: string;
  };
  // evaluation?: {
  //   keyword_coverage?: number;
  //   relevance_score: number;
  //   faithfulness_score: number;
  //   overall: number;
  // };
}

export interface UploadResponse {
  filename: string;
  chunks: number;
}

export interface StatsResponse {
  total_chunks: number;
  unique_sources: number;
  sources: string[];
}