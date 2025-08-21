import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import api from './api';
import { Artisan, Category, Reservation, Slot, AuthTokens, RegisterData, LoginData, CreateReservationData } from './types';

// Auth queries
export const useLogin = () => {
  return useMutation({
    mutationFn: async (data: LoginData): Promise<AuthTokens> => {
      const response = await api.post('/auth/login/', data);
      return response.data;
    },
    onSuccess: (data) => {
      localStorage.setItem('access_token', data.access);
      localStorage.setItem('refresh_token', data.refresh);
    },
  });
};

export const useRegister = () => {
  return useMutation({
    mutationFn: async (data: RegisterData): Promise<{ message: string }> => {
      const response = await api.post('/auth/register/', data);
      return response.data;
    },
  });
};

export const useMe = () => {
  return useQuery({
    queryKey: ['me'],
    queryFn: async (): Promise<Artisan> => {
      const response = await api.get('/auth/me/');
      return response.data;
    },
    enabled: !!localStorage.getItem('access_token'),
  });
};

// Artisans queries
export const useArtisans = (params?: { categorie?: string; ville?: string; q?: string; page?: number }) => {
  return useQuery({
    queryKey: ['artisans', params],
    queryFn: async (): Promise<{ results: Artisan[]; count: number; next: string | null; previous: string | null }> => {
      const response = await api.get('/artisans/', { params });
      return response.data;
    },
  });
};

export const useArtisan = (id: number) => {
  return useQuery({
    queryKey: ['artisan', id],
    queryFn: async (): Promise<Artisan> => {
      const response = await api.get(`/artisans/${id}/`);
      return response.data;
    },
  });
};

export const useUpdateArtisan = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async ({ id, data }: { id: number; data: Partial<Artisan> }): Promise<Artisan> => {
      const response = await api.put(`/artisans/${id}/`, data);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['me'] });
      queryClient.invalidateQueries({ queryKey: ['artisans'] });
    },
  });
};

// Categories queries
export const useCategories = () => {
  return useQuery({
    queryKey: ['categories'],
    queryFn: async (): Promise<Category[]> => {
      const response = await api.get('/categories/');
      return response.data;
    },
  });
};

// Slots queries
export const useSlots = () => {
  return useQuery({
    queryKey: ['slots'],
    queryFn: async (): Promise<Slot[]> => {
      const response = await api.get('/slots/');
      return response.data;
    },
    enabled: !!localStorage.getItem('access_token'),
  });
};

export const useCreateSlots = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (data: Omit<Slot, 'id' | 'artisan'>[]): Promise<Slot[]> => {
      const response = await api.post('/slots/', data);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['slots'] });
    },
  });
};

export const useUpdateSlot = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async ({ id, data }: { id: number; data: Partial<Slot> }): Promise<Slot> => {
      const response = await api.put(`/slots/${id}/`, data);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['slots'] });
    },
  });
};

export const useDeleteSlot = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async (id: number): Promise<void> => {
      await api.delete(`/slots/${id}/`);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['slots'] });
    },
  });
};

// Reservations queries
export const useReservations = (params?: { page?: number }) => {
  return useQuery({
    queryKey: ['reservations', params],
    queryFn: async (): Promise<{ results: Reservation[]; count: number; next: string | null; previous: string | null }> => {
      const response = await api.get('/reservations/', { params });
      return response.data;
    },
    enabled: !!localStorage.getItem('access_token'),
  });
};

export const useCreateReservation = () => {
  return useMutation({
    mutationFn: async (data: CreateReservationData): Promise<Reservation> => {
      const response = await api.post('/reservations/public/', data);
      return response.data;
    },
  });
};

export const useUpdateReservation = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async ({ id, data }: { id: number; data: Partial<Reservation> }): Promise<Reservation> => {
      const response = await api.put(`/reservations/${id}/`, data);
      return response.data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['reservations'] });
    },
  });
};

