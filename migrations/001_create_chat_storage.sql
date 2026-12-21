BEGIN;

CREATE TABLE chat_messages (
    message_id uuid PRIMARY KEY,
    streamer text NOT NULL,
    author text NOT NULL,
    content text NOT NULL,
    sent_at timestamptz NOT NULL,
    received_at timestamptz NOT NULL,
    masked_content text,
    toxicity_score double precision CHECK (toxicity_score BETWEEN 0 AND 1),
    topics jsonb NOT NULL
);

CREATE INDEX chat_messages_streamer_sent_idx
    ON chat_messages (streamer, sent_at DESC, message_id DESC);

CREATE TABLE analysis_results (
    result_id uuid PRIMARY KEY,
    message_id uuid NOT NULL REFERENCES chat_messages (message_id),
    toxicity_level text NOT NULL,
    toxicity_level_score double precision NOT NULL
        CHECK (toxicity_level_score BETWEEN 0 AND 1),
    toxicity_score double precision NOT NULL CHECK (toxicity_score BETWEEN 0 AND 1),
    topics jsonb NOT NULL,
    analyzed_at timestamptz NOT NULL,
    provider text NOT NULL
);

CREATE INDEX analysis_results_message_idx ON analysis_results (message_id);

COMMIT;
