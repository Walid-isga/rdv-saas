export interface Category {
  id: number;
  name: string;
  slug: string;
  icon?: string;
}

export interface Artisan {
  id: number;
  user_email: string;
  display_name: string;
  slug: string;
  metiers: Category[];
  ville: string;
  adresse?: string;
  whatsapp_number: string;
  bio?: string;
  photo_url?: string;
  rating_avg: number;
  rating_count: number;
  is_active: boolean;
  created_at: string;
}

export interface Slot {
  id: number;
  artisan: number;
  weekday: number;
  start_time: string;
  end_time: string;
  is_closed: boolean;
}

export interface Reservation {
  id: number;
  artisan: number;
  client_name: string;
  client_phone: string;
  date: string;
  start_time: string;
  status: 'pending' | 'confirmed' | 'canceled';
  notes?: string;
  created_at: string;
}

export interface AuthTokens {
  access: string;
  refresh: string;
}

export interface RegisterData {
  email: string;
  password: string;
  display_name: string;
  whatsapp_number: string;
  ville: string;
}

export interface LoginData {
  username: string;
  password: string;
}

export interface CreateReservationData {
  artisan: number;
  client_name: string;
  client_phone: string;
  date: string;
  start_time: string;
  notes?: string;
}

