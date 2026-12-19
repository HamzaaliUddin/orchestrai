import { useQuery } from "@tanstack/react-query";
import { apiRequest } from "../lib/api";

type HealthCheckResponse = {
  status: string;
};

export function useHealthCheck() {
  return useQuery<HealthCheckResponse>({
    queryKey: ["health-check"],
    queryFn: () => apiRequest<HealthCheckResponse>("/health"),
  });
}
