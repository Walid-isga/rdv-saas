'use client';

import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { Star, MapPin } from 'lucide-react';
import { Artisan } from '@/lib/types';
import Link from 'next/link';

interface ArtisanCardProps {
  artisan: Artisan;
}

export function ArtisanCard({ artisan }: ArtisanCardProps) {
  const getInitials = (name: string) => {
    return name
      .split(' ')
      .map(n => n[0])
      .join('')
      .toUpperCase()
      .slice(0, 2);
  };

  return (
    <Card className="group hover:shadow-lg transition-all duration-300 hover:-translate-y-1">
      <CardContent className="p-6">
        <div className="flex items-start space-x-4">
          {/* Avatar */}
          <Avatar className="h-16 w-16 group-hover:scale-105 transition-transform">
            <AvatarImage src={artisan.photo_url} alt={artisan.display_name} />
            <AvatarFallback className="bg-blue-100 text-blue-600 font-semibold">
              {getInitials(artisan.display_name)}
            </AvatarFallback>
          </Avatar>

          {/* Contenu */}
          <div className="flex-1 min-w-0">
            <div className="flex items-start justify-between">
              <div>
                <h3 className="font-semibold text-lg text-gray-900 truncate">
                  {artisan.display_name}
                </h3>
                <div className="flex items-center text-sm text-gray-500 mt-1">
                  <MapPin className="h-4 w-4 mr-1" />
                  {artisan.ville}
                </div>
              </div>

              {/* Rating */}
              <div className="flex items-center space-x-1">
                <Star className="h-4 w-4 fill-yellow-400 text-yellow-400" />
                <span className="text-sm font-medium">{artisan.rating_avg}</span>
                <span className="text-sm text-gray-500">({artisan.rating_count})</span>
              </div>
            </div>

            {/* Métiers */}
            <div className="flex flex-wrap gap-2 mt-3">
              {artisan.metiers.map((metier) => (
                <Badge key={metier.id} variant="secondary" className="text-xs">
                  {metier.name}
                </Badge>
              ))}
            </div>

            {/* Bio */}
            {artisan.bio && (
              <p className="text-sm text-gray-600 mt-3 line-clamp-2">
                {artisan.bio}
              </p>
            )}

            {/* Action */}
            <div className="mt-4">
              <Link href={`/artisan/${artisan.id}`}>
                <Button className="w-full bg-blue-600 hover:bg-blue-700">
                  Réserver
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

