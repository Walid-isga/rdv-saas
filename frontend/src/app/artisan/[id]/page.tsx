'use client';

import { useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import { Header } from '@/components/layout/header';
import { Footer } from '@/components/layout/footer';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Badge } from '@/components/ui/badge';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { Skeleton } from '@/components/ui/skeleton';
import { LoadingSpinner } from '@/components/ui/loading-spinner';
import { 
  Star, 
  MapPin, 
  Phone, 
  Calendar, 
  Clock, 
  ArrowLeft,
  MessageCircle,
  User
} from 'lucide-react';
import { useArtisan, useCreateReservation } from '@/lib/queries';
import { toast } from 'sonner';

export default function ArtisanProfilePage() {
  const params = useParams();
  const router = useRouter();
  const artisanId = parseInt(params.id as string);
  
  const [selectedDate, setSelectedDate] = useState('');
  const [selectedTime, setSelectedTime] = useState('');
  const [clientName, setClientName] = useState('');
  const [clientPhone, setClientPhone] = useState('');
  const [notes, setNotes] = useState('');

  const { data: artisan, isLoading, error } = useArtisan(artisanId);
  const createReservationMutation = useCreateReservation();

  const getInitials = (name: string) => {
    return name
      ?.split(' ')
      .map(n => n[0])
      .join('')
      .toUpperCase()
      .slice(0, 2) || 'AR';
  };

  const availableTimeSlots = [
    '09:00', '09:30', '10:00', '10:30', '11:00', '11:30',
    '14:00', '14:30', '15:00', '15:30', '16:00', '16:30', '17:00', '17:30'
  ];

  const handleReservation = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!selectedDate || !selectedTime || !clientName || !clientPhone) {
      toast.error('Veuillez remplir tous les champs obligatoires');
      return;
    }

    try {
      await createReservationMutation.mutateAsync({
        artisan: artisanId,
        client_name: clientName,
        client_phone: clientPhone,
        date: selectedDate,
        start_time: selectedTime,
        notes: notes,
      });

      toast.success('Réservation créée avec succès ! L\'artisan va vous confirmer rapidement.');
      
      // Reset form
      setSelectedDate('');
      setSelectedTime('');
      setClientName('');
      setClientPhone('');
      setNotes('');
    } catch (error: any) {
      toast.error(error.response?.data?.detail || 'Erreur lors de la réservation');
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-white">
        <Header />
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-2">
              <Card>
                <CardContent className="p-6">
                  <div className="flex items-start space-x-6">
                    <Skeleton className="h-24 w-24 rounded-full" />
                    <div className="flex-1 space-y-4">
                      <Skeleton className="h-6 w-48" />
                      <Skeleton className="h-4 w-32" />
                      <Skeleton className="h-4 w-64" />
                      <div className="flex space-x-2">
                        <Skeleton className="h-6 w-16" />
                        <Skeleton className="h-6 w-20" />
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
            <div>
              <Card>
                <CardHeader>
                  <Skeleton className="h-6 w-32" />
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <Skeleton className="h-10 w-full" />
                    <Skeleton className="h-10 w-full" />
                    <Skeleton className="h-10 w-full" />
                  </div>
                </CardContent>
              </Card>
            </div>
          </div>
        </div>
        <Footer />
      </div>
    );
  }

  if (error || !artisan) {
    return (
      <div className="min-h-screen bg-white">
        <Header />
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="text-center">
            <h1 className="text-2xl font-bold text-gray-900 mb-4">Artisan non trouvé</h1>
            <p className="text-gray-600 mb-8">L&apos;artisan que vous recherchez n&apos;existe pas ou n&apos;est plus disponible.</p>
            <Link href="/">
              <Button>
                <ArrowLeft className="h-4 w-4 mr-2" />
                Retour à l&apos;accueil
              </Button>
            </Link>
          </div>
        </div>
        <Footer />
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-white">
      <Header />
      
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Back button */}
        <div className="mb-6">
          <Button variant="ghost" onClick={() => router.back()}>
            <ArrowLeft className="h-4 w-4 mr-2" />
            Retour
          </Button>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Artisan Profile */}
          <div className="lg:col-span-2">
            <Card>
              <CardContent className="p-6">
                <div className="flex items-start space-x-6">
                  <Avatar className="h-24 w-24">
                    <AvatarImage src={artisan.photo_url} alt={artisan.display_name} />
                    <AvatarFallback className="bg-blue-100 text-blue-600 text-xl font-semibold">
                      {getInitials(artisan.display_name)}
                    </AvatarFallback>
                  </Avatar>

                  <div className="flex-1">
                    <div className="flex items-start justify-between">
                      <div>
                        <h1 className="text-2xl font-bold text-gray-900 mb-2">
                          {artisan.display_name}
                        </h1>
                        <div className="flex items-center space-x-4 text-sm text-gray-600 mb-4">
                          <div className="flex items-center">
                            <MapPin className="h-4 w-4 mr-1" />
                            {artisan.ville}
                          </div>
                          <div className="flex items-center">
                            <Phone className="h-4 w-4 mr-1" />
                            {artisan.whatsapp_number}
                          </div>
                        </div>
                      </div>

                      <div className="flex items-center space-x-1">
                        <Star className="h-5 w-5 fill-yellow-400 text-yellow-400" />
                        <span className="font-medium">{artisan.rating_avg}</span>
                        <span className="text-gray-500">({artisan.rating_count} avis)</span>
                      </div>
                    </div>

                    <div className="flex flex-wrap gap-2 mb-4">
                      {artisan.metiers.map((metier) => (
                        <Badge key={metier.id} variant="secondary">
                          {metier.name}
                        </Badge>
                      ))}
                    </div>

                    {artisan.bio && (
                      <p className="text-gray-700 leading-relaxed">
                        {artisan.bio}
                      </p>
                    )}

                    {artisan.adresse && (
                      <div className="mt-4 p-3 bg-gray-50 rounded-lg">
                        <p className="text-sm text-gray-600">
                          <strong>Adresse :</strong> {artisan.adresse}
                        </p>
                      </div>
                    )}
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Contact Actions */}
            <div className="mt-6 grid grid-cols-1 sm:grid-cols-2 gap-4">
              <Button 
                className="bg-green-600 hover:bg-green-700"
                onClick={() => window.open(`https://wa.me/${artisan.whatsapp_number.replace('+', '')}`, '_blank')}
              >
                <MessageCircle className="h-4 w-4 mr-2" />
                Contacter sur WhatsApp
              </Button>
              <Button variant="outline">
                <Phone className="h-4 w-4 mr-2" />
                Appeler directement
              </Button>
            </div>
          </div>

          {/* Reservation Form */}
          <div>
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center">
                  <Calendar className="h-5 w-5 mr-2" />
                  Réserver un créneau
                </CardTitle>
                <CardDescription>
                  Choisissez une date et heure pour votre rendez-vous
                </CardDescription>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleReservation} className="space-y-4">
                  <div>
                    <Label htmlFor="client_name">Votre nom *</Label>
                    <Input
                      id="client_name"
                      type="text"
                      value={clientName}
                      onChange={(e) => setClientName(e.target.value)}
                      placeholder="Jean Dupont"
                      required
                      className="mt-1"
                    />
                  </div>

                  <div>
                    <Label htmlFor="client_phone">Votre téléphone *</Label>
                    <Input
                      id="client_phone"
                      type="tel"
                      value={clientPhone}
                      onChange={(e) => setClientPhone(e.target.value)}
                      placeholder="+212600000000"
                      required
                      className="mt-1"
                    />
                  </div>

                  <div>
                    <Label htmlFor="date">Date souhaitée *</Label>
                    <Input
                      id="date"
                      type="date"
                      value={selectedDate}
                      onChange={(e) => setSelectedDate(e.target.value)}
                      min={new Date().toISOString().split('T')[0]}
                      required
                      className="mt-1"
                    />
                  </div>

                  <div>
                    <Label>Heure souhaitée *</Label>
                    <div className="grid grid-cols-3 gap-2 mt-2">
                      {availableTimeSlots.map((time) => (
                        <Button
                          key={time}
                          type="button"
                          variant={selectedTime === time ? 'default' : 'outline'}
                          size="sm"
                          onClick={() => setSelectedTime(time)}
                          className="text-xs"
                        >
                          {time}
                        </Button>
                      ))}
                    </div>
                  </div>

                  <div>
                    <Label htmlFor="notes">Notes (optionnel)</Label>
                    <Input
                      id="notes"
                      type="text"
                      value={notes}
                      onChange={(e) => setNotes(e.target.value)}
                      placeholder="Précisions sur votre demande..."
                      className="mt-1"
                    />
                  </div>

                  <Button
                    type="submit"
                    className="w-full bg-blue-600 hover:bg-blue-700"
                    disabled={createReservationMutation.isPending}
                  >
                    {createReservationMutation.isPending ? (
                      <>
                        <LoadingSpinner size="sm" className="mr-2" />
                        Réservation en cours...
                      </>
                    ) : (
                      <>
                        <Calendar className="h-4 w-4 mr-2" />
                        Réserver maintenant
                      </>
                    )}
                  </Button>

                  <div className="text-xs text-gray-500 text-center">
                    Vous recevrez une confirmation par WhatsApp
                  </div>
                </form>
              </CardContent>
            </Card>

            {/* Availability Info */}
            <Card className="mt-6">
              <CardHeader>
                <CardTitle className="text-lg flex items-center">
                  <Clock className="h-4 w-4 mr-2" />
                  Disponibilités
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span>Lundi - Vendredi</span>
                    <span className="text-gray-600">9h00 - 18h00</span>
                  </div>
                  <div className="flex justify-between">
                    <span>Samedi</span>
                    <span className="text-gray-600">9h00 - 16h00</span>
                  </div>
                  <div className="flex justify-between">
                    <span>Dimanche</span>
                    <span className="text-red-600">Fermé</span>
                  </div>
                </div>
                <div className="mt-4 p-3 bg-blue-50 rounded-lg">
                  <p className="text-xs text-blue-700">
                    💡 Les créneaux sont confirmés sous 2h en moyenne
                  </p>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>

      <Footer />
    </div>
  );
}

